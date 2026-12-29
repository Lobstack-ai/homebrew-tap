"""Put the newest LobstackOS release in the cask.

The version and the checksum both come from the release on GitHub, which lists a
SHA-256 for every file. The file is then fetched from the address the cask uses,
and has to match: a cask that points at the wrong file is worse than an old one.
"""

import hashlib
import json
import pathlib
import re
import subprocess
import sys

CASK = pathlib.Path("Casks/lobstack.rb")


def newest() -> dict:
    out = subprocess.run(["gh", "api", "repos/Lobstack-ai/app/releases/latest"], check=True, capture_output=True, text=True)
    return json.loads(out.stdout)


def parts(version: str) -> tuple[int, ...]:
    return tuple(int(n) for n in version.split("."))


def main() -> None:
    release = newest()
    version = release["tag_name"].removeprefix("v")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        sys.exit(f"{version} isn't a version this knows how to read")
    cask = CASK.read_text()
    now = re.search(r'version "([^"]+)"', cask).group(1)
    if parts(version) <= parts(now):
        print(f"Already at {now}")
        return

    name = f"Lobstack_{version}_aarch64.dmg"
    asset = next((a for a in release["assets"] if a["name"] == name), None)
    if not asset or not (asset.get("digest") or "").startswith("sha256:"):
        sys.exit(f"The release has no {name} with a checksum")
    sha = asset["digest"].removeprefix("sha256:")

    url = re.search(r'url "([^"]+)",?\n', cask).group(1).replace("#{version}", version)
    subprocess.run(["curl", "--fail", "--silent", "--show-error", "--location", "--retry", "3", "--output", "/tmp/lobstack.dmg", url], check=True)
    got = hashlib.sha256(pathlib.Path("/tmp/lobstack.dmg").read_bytes()).hexdigest()
    if got != sha:
        sys.exit(f"The file at the cask's address isn't the one in the release: {got}, not {sha}")

    cask = re.sub(r'version "[^"]+"', f'version "{version}"', cask, count=1)
    cask = re.sub(r'sha256 "[^"]+"', f'sha256 "{sha}"', cask, count=1)
    CASK.write_text(cask)
    print(f"{now} is now {version}")


main()
