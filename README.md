# Lobstack Homebrew tap

```sh
brew install --cask lobstack-ai/tap/lobstack
```

Installs [Lobstack](https://www.lobstack.ai), the desktop app where AI agents ask before they act. Apple Silicon Macs. The app updates itself afterwards.

- Cask: [`Casks/lobstack.rb`](Casks/lobstack.rb). Its source of truth is `packaging/homebrew` in the app repository.
- New version: `brew bump-cask-pr --version X.Y.Z lobstack-ai/tap/lobstack`, or edit `version` and `sha256` (`shasum -a 256` of the new `.dmg`).
- Problems: [lobstack.ai/docs/support](https://www.lobstack.ai/docs/support).
