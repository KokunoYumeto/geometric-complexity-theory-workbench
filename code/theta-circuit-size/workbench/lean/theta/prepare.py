#!/usr/bin/env python3
"""Fetch hash-pinned external proof dependencies into a separate build folder."""
from __future__ import annotations
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shutil
import urllib.request

HERE = Path(__file__).resolve().parent

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    dest = args.directory.resolve()
    if dest == HERE or HERE in dest.parents:
        parser.error("choose an external build directory, outside the returned proof folder")
    marker = dest / ".theta-prepared"
    if dest.exists() and any(dest.iterdir()) and not marker.exists():
        parser.error("directory is nonempty and was not prepared by this script")
    dest.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((HERE / "DEPENDENCIES.json").read_text())
    source = (HERE / "ThetaDecision.lean").read_bytes()
    if hashlib.sha256(source).hexdigest() != manifest["source_sha256"]:
        raise RuntimeError("original proof hash differs from the frozen manifest")
    def fetch(item: dict) -> None:
        relative = Path(item["path"])
        if relative.is_absolute() or ".." in relative.parts:
            raise RuntimeError("unsafe dependency path")
        path = dest / relative
        if path.exists():
            data = path.read_bytes()
            if hashlib.sha256(data).hexdigest() == item["sha256"]:
                return
        request = urllib.request.Request(item["url"], headers={"User-Agent": "theta-proof-replay/1"})
        data = urllib.request.urlopen(request, timeout=60).read()
        if len(data) != item["bytes"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise RuntimeError("dependency hash or length mismatch: " + item["path"])
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    with ThreadPoolExecutor(max_workers=6) as executor:
        list(executor.map(fetch, manifest["sources"]))
    (dest / "lakefile.toml").write_text(
        'name = "theta_replay"\n\n[[require]]\nname = "mathlib"\n'
        'git = "' + manifest["mathlib_repository"] + '"\n'
        'rev = "' + manifest["mathlib_commit"] + '"\n\n'
        '[[lean_lib]]\nname = "PEqualNP"\n')
    (dest / "lean-toolchain").write_text(manifest["lean"] + "\n")
    (dest / "ThetaDecision.lean").write_bytes(source)
    marker.write_text("Hash-pinned external build material, not a return artifact.\n")
    print("Prepared", len(manifest["sources"]), "verified sources in", dest)

if __name__ == "__main__":
    main()
