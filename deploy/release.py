import hashlib
import json
from pathlib import Path
import subprocess as sp
import sys


def build(ref, directory, label):
    """Archive tracked files from one commit. Never package the working tree."""
    sha = sp.check_output(["git", "rev-parse", ref + "^{commit}"], text=True).strip()
    ver = sp.check_output(["git", "show", sha + ":VERSION"], text=True).strip()
    if "v" + ver != label:
        raise ValueError("VERSION and label must agree")
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    package = directory / ("huixue-" + label + ".zip")
    if package.exists():
        raise FileExistsError(package)
    sp.run(["git", "archive", "--format=zip", "--prefix=huixue/",
            "-o", str(package), sha], check=True)
    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    info = {"tag": label, "commit": sha, "file": package.name,
            "sha256": digest, "bytes": package.stat().st_size}
    package.with_suffix(".sha256").write_text(digest + "  " + package.name + "\n", encoding="ascii")
    package.with_suffix(".json").write_text(json.dumps(info, indent=2) + "\n", encoding="ascii")
    print(json.dumps(info))


if __name__ == "__main__":
    build(*sys.argv[1:])
