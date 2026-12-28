"""Capture selected iTerm preferences or merge them into a closed iTerm."""
import argparse
import os
import plistlib
import subprocess
from pathlib import Path

DOMAIN = "com.googlecode.iterm2"
SNAPSHOT = Path(__file__).with_name("iterm.plist")
KEYS = """
Default Bookmark Guid
Custom Color Presets
GlobalKeyMap
NSUserKeyEquivalents
PointerActions
SwitchWindowModifier
Hotkey
HotkeyCode
HotkeyChar
HotkeyModifiers
HotkeyMigratedFromSingleToMulti
RememberWindowPositions
DimBackgroundWindows
SplitPaneDimmingAmount
BadgeFontIsBold
ApplePressAndHoldEnabled
WindowPlacement
ShowFullScreenTabBar
PreventEscapeSequenceFromClearingHistory
SoundForEsc
HapticFeedbackForEsc
VisualIndicatorForEsc
""".strip().splitlines()


def capture(current):
    data = {k: current[k] for k in KEYS if k in current}
    data["New Bookmarks"] = current["New Bookmarks"]
    for profile in data["New Bookmarks"]:
        for key in ("Working Directory", "AWDS Window Directory",
                    "AWDS Tab Directory", "AWDS Pane Directory"):
            if key in profile:
                profile[key] = "~/git"
    raw = plistlib.dumps(data)
    if b"/Users/" in raw:
        raise SystemExit("Review remaining user paths before capture")
    SNAPSHOT.write_bytes(raw)


def merge(current, saved, home):
    profiles = saved["New Bookmarks"]
    ids = {p["Guid"] for p in profiles}
    for profile in profiles:
        for key, value in profile.items():
            if value == "~/git":
                profile[key] = str(home / "git")
    profiles.extend(p for p in current.get("New Bookmarks", []) if p.get("Guid") not in ids)
    return {**current, **saved}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["capture", "restore"])
    args = parser.parse_args()
    raw = subprocess.check_output(["defaults", "export", DOMAIN, "-"])
    binary = subprocess.check_output(["plutil", "-convert", "binary1", "-o", "-", "-"], input=raw)
    current = plistlib.loads(binary)
    if args.action == "capture":
        capture(current)
    else:
        if subprocess.run(["pgrep", "-x", "iTerm2"]).returncode != 1:
            raise SystemExit("Quit iTerm2 and retry from Terminal.app")
        if current.get("LoadPrefsFromCustomFolder"):
            raise SystemExit("Disable iTerm custom preferences folder before restoring")
        merged = merge(current, plistlib.loads(SNAPSHOT.read_bytes()), Path.home())
        if merged != current:
            if current:
                backup = Path(os.environ["BACKUP"]) / "iterm-original.plist"
                backup.write_bytes(binary)
            subprocess.run(["defaults", "import", DOMAIN, "-"],
                           input=plistlib.dumps(merged, fmt=plistlib.FMT_BINARY), check=True)
