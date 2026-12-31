cask "lobstack" do
  version "0.14.1"
  sha256 "804bf9509822ecac74a81713abf6ff7cf27ba9d2316a721768c53c9bcabe4d45"

  # lobstack.ai's own download address. `version=` pins it to this one release,
  # so the file and its checksum stay the same after a newer one comes out.
  url "https://www.lobstack.ai/api/download/app?platform=macos&version=#{version}&asset=Lobstack_#{version}_aarch64.dmg&utm_source=homebrew"
  name "Lobstack"
  desc "Desktop where AI agents do real work and ask first"
  homepage "https://www.lobstack.ai/"

  livecheck do
    url "https://github.com/Lobstack-ai/app"
    strategy :github_latest
  end

  # The app updates itself (Settings › About & Updates).
  auto_updates true
  depends_on arch: :arm64
  depends_on macos: ">= :catalina"

  app "Lobstack.app"

  zap trash: [
    "~/Library/Application Support/ai.lobstack.lobbot",
    "~/Library/Caches/ai.lobstack.lobbot",
    "~/Library/Preferences/ai.lobstack.lobbot.plist",
    "~/Library/Saved Application State/ai.lobstack.lobbot.savedState",
    "~/Library/WebKit/ai.lobstack.lobbot",
  ]
end
