[[ -n $HOMEBREW_PREFIX ]] || source "$HOME/.config/machine-preferences/profile.zsh"
export ZSH="$HOME/.oh-my-zsh"
ZSH_THEME=muse
plugins=(git)
source "$ZSH/oh-my-zsh.sh"

export CLICOLOR=1 LSCOLORS=gxFxCxDxBxegedabagaced
export PYTHON="$HOMEBREW_PREFIX/opt/python@3.11/bin/python3.11"
export NVM_DIR="$HOME/.nvm"
source "$HOMEBREW_PREFIX/opt/nvm/nvm.sh"
[[ ! -s "$HOMEBREW_PREFIX/opt/nvm/etc/bash_completion.d/nvm" ]] ||
  source "$HOMEBREW_PREFIX/opt/nvm/etc/bash_completion.d/nvm"

alias branch_sort='git branch --sort=-committerdate'
alias ls='ls -Alh'
alias edit_bash='vi ~/.zshrc'
alias source_bash='source ~/.zshrc'
alias g='cd ~/git'
alias finder='command open .'
alias activate_python='source .env3/bin/activate'
alias gs='git status'
alias gd='git diff'
alias gds='git diff --staged'
alias killnode='killall node'
[[ ! -d /Applications/WebStorm.app ]] || alias openw='command open -a WebStorm .'
[[ ! -d "/Applications/Antigravity IDE.app" ]] || alias agide='command open -a "Antigravity IDE" .'

if [[ $TERM_PROGRAM == iTerm.app ]]; then
  integration=/Applications/iTerm.app/Contents/Resources/iterm2_shell_integration.zsh
  [[ ! -s $integration ]] || source "$integration"
  unset integration
fi
[[ ! -f ~/.zshrc.local ]] || source ~/.zshrc.local
