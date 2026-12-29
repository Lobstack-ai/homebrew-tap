<p align="center">
  <a href="https://www.lobstack.ai/download">
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Lobstack-ai/.github/main/profile/assets/banner-light.png">
      <img src="https://raw.githubusercontent.com/Lobstack-ai/.github/main/profile/assets/banner-dark.png" alt="Lobstack. The computer where AI does the work and asks first, beside the LobstackOS desktop." width="900">
    </picture>
  </a>
</p>

# homebrew-tap

The Homebrew tap that installs LobstackOS on a Mac.

```sh
brew install --cask lobstack-ai/tap/lobstack
```

LobstackOS is a desktop where AI agents do real work and ask before
they change anything. This cask is for Apple Silicon Macs on macOS Catalina or
later. There is no Intel build. After the install, the app updates itself.

On Windows or Linux, get the app from
[lobstack.ai/download](https://www.lobstack.ai/download).

## What is in it

- [`Casks/lobstack.rb`](Casks/lobstack.rb), the cask. It downloads the signed
  `.dmg` for one pinned version from lobstack.ai's download route.
- `brew uninstall --zap --cask lobstack` also removes the support, cache and
  preference folders the cask lists.

## Updating the cask

It updates itself. A few times a day, [`update.yml`](.github/workflows/update.yml)
looks at the app's newest release, checks that the file at the cask's address is
the one in that release, and saves the new version here. To have it look now, run
**Update the cask** from the Actions tab.

## Links

- [lobstack.ai](https://www.lobstack.ai)
- [App source](https://github.com/Lobstack-ai/app), Apache-2.0
- [Docs](https://www.lobstack.ai/docs) · [Support](https://www.lobstack.ai/docs/support)
