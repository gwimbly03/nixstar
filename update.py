import base64
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

if len(sys.argv) > 2 or any(arg.startswith("-") for arg in sys.argv[1:]):
    sys.exit("Usage: nix run .#update [Titanfall2-directory]")

flake = Path("flake.nix")
if not flake.is_file() or not Path("install.sh").is_file():
    sys.exit("Run this command from the nixstar folder.")
original = flake.read_text()
version_line = re.compile(r'^      version = "(\d+\.\d+\.\d+)";$', re.M)
hash_line = re.compile(r'^        hash = "sha256-[A-Za-z0-9+/]{43}=";$', re.M)
if len(version_line.findall(original)) != 1 or len(hash_line.findall(original)) != 1:
    sys.exit("Could not identify the unique Northstar version and hash.")

release = json.loads(subprocess.check_output([
    "curl", "-fsSL", "--retry", "2", "--max-time", "30",
    "https://api.github.com/repos/R2Northstar/Northstar/releases/latest"
]))
tag = release["tag_name"]
if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
    sys.exit("Unexpected release tag.")
version = tag[1:]
current = version_line.findall(original)[0]
if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
    sys.exit("Refusing to downgrade Northstar.")
assets = [a for a in release["assets"] if a["name"] == f"Northstar.release.{tag}.zip"]
if len(assets) != 1 or not re.fullmatch(r"sha256:[0-9a-f]{64}", assets[0].get("digest") or ""):
    sys.exit("Missing release ZIP or SHA-256 digest.")
digest = base64.b64encode(bytes.fromhex(assets[0]["digest"][7:])).decode()
candidate = version_line.sub(f'      version = "{version}";', original)
candidate = hash_line.sub(f'        hash = "sha256-{digest}";', candidate)
if candidate != original and current == version:
    sys.exit("The digest changed for the same version. Review the release manually.")

if candidate != original:
    print(f"Verifying Northstar {current} → {version}", flush=True)
    with tempfile.TemporaryDirectory(dir=".") as folder:
        for name in ("flake.lock", "install.sh", "update.py"):
            shutil.copy(name, folder)
        staged = Path(folder) / "flake.nix"
        staged.write_text(candidate)
        subprocess.run(["nix", "build", "--no-link", "--no-write-lock-file",
                        f"path:{staged.parent.resolve()}#northstar"], check=True)
        if flake.read_text() != original:
            sys.exit("flake.nix changed during the update. Please retry.")
        shutil.copymode(flake, staged)
        staged.replace(flake)
    print(f"Pinned Northstar {version}.", flush=True)
else:
    print(f"Already pinned to Northstar {version}.", flush=True)
sys.exit(subprocess.call(["nix", "run", ".", "--", *sys.argv[1:]]))
