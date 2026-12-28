# New Mac setup

When asked to set up this Mac, read README.md and run ./setup as the signed-in
user from the checkout. Keep iTerm2 closed during restore. Never force quit it.
If an Apple installer, password prompt or permission dialog requires the user,
explain what to complete and resume when ready. Rerun ./setup after CLT installs.

Use the core Brewfile by default. Only install optional packages or full Xcode
on request. Check existing shell startup files for duplicate Oh My Zsh or nvm
initialization and symlinks before setup. Preserve unrelated settings and
keep local additions in ~/.zshrc.local. Never commit credentials, raw defaults
exports, history, backups or private project paths. Never run capture during
setup. Run the README verification steps and report anything still pending.
