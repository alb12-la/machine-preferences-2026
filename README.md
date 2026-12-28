# Mac terminal setup

On a fresh Mac, open Terminal.app and run `xcode-select --install` if Git
is unavailable. Finish the Apple dialog, clone this repo and ask your agent
to **set up this Mac following AGENTS.md**. Or quit iTerm2 and run `./setup`
from the checkout. Use your regular account and stay available for prompts.

## What gets restored

- Xcode Command Line Tools, matching the source Mac. For full Xcode, install
  it from the Mac App Store, launch it to finish setup and select its developer
  directory with `sudo xcode-select -s /Applications/Xcode.app/Contents/Developer`.
- Homebrew via its official installer if missing, iTerm2, GitHub CLI, Python
  3.11 and 3.13, Yarn and nvm. Each run sets the nvm default to Node 20 for
  compatibility. Use a project's own Node version when available.
- Oh My Zsh with Muse, Git plugin, colored listings, iTerm shell integration
  and the aliases in interactive.zsh. Use `g` for ~/git, `gs` for status,
  `gd` for diff and `gds` for staged changes. The standard macOS `open`
  command remains available. Use `agide` if Antigravity IDE is installed.
- iTerm profiles concha-default and Hotkey Window, SF Mono 15 and 13,
  color presets, Option–Space and pointer gestures. All starting directories
  resolve to ~/git. Matching profile IDs and selected global preferences are
  replaced. Other profiles remain. Saved layouts and session data stay local.

For the remaining Homebrew tools from the old machine, review Brewfile.optional
and run `brew bundle install --file=Brewfile.optional --no-upgrade` if wanted.
This does not migrate databases, logins, global npm packages, AI CLIs, project
aliases or the old permission-bypassing Claude wrapper.

## Verify

In a new login shell run `brew bundle check --file=Brewfile` from the checkout,
then `xcrun --find clang`, `nvm current`, `"$PYTHON" --version` and `alias gs`.
In iTerm confirm the default directory, toggle Option–Space, and swipe left
or right with three fingers for tabs and up or down for windows. Check macOS
shortcut and trackpad conflicts if needed.

## Maintaining settings

Setup copies the two zsh files into ~/.config/machine-preferences and appends
one source line per startup file. Edit the repo and rerun setup to refresh.
Use ~/.zshrc.local for personal overrides. Before replacing existing files,
setup saves originals under the printed private backup directory. To undo,
restore those copies or remove newly added source lines. With iTerm closed,
use `defaults import com.googlecode.iterm2 /absolute/path/to/iterm-original.plist`
if a backup exists. Installed packages remain.

To refresh the snapshot on a configured Mac, quit iTerm and run
`/usr/bin/python3 iterm.py capture`. This normalizes profile directories to
~/git. Review the diff for private commands, shortcuts and paths before committing.
