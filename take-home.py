#!/usr/bin/env python3
"""Download Mira's pinned source snapshots. Python 3.9+ with the standard library.

python3 take-home.py --list
python3 take-home.py mira-fm formfall-garden
python3 take-home.py --all --to ./Mira-projects

Run without arguments to list. This tool downloads source, never runs it, and
never replaces an existing project. Source snapshots do not include Git history,
browser data, credentials or private media. Use git clone for active development.
"""
import argparse
import hashlib
import io
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
import zipfile

# Full commit, file count, total uncompressed bytes, canonical tree SHA-256.
PROJECTS = {
    "mira-fm": (
        "001ec616b209194bcf3a9b4edd69a592ad8368a8", 16, 4572311,
        "39af6979833158a8b5e3415a29bb4757eec9c5a00803b520e5799ce0d19b0e60",
    ),
    "alpine-desk": (
        "6fbbd7ae17c3b6bce5cfcbd4a7c51431054b65f0", 49, 523424,
        "36104c7ed8bdc173d2928479fd50fbd7f9e40ead0c3df66f7f696011366ea086",
    ),
    "formfall-garden": (
        "df7b356fc24786569b0c2bfe381f4885ae70bb3b", 17, 1240036,
        "971926ff4dfdad7d2d9da5cf07a46dd9303cdac0fffabb1bfa6781ae67c0a1fe",
    ),
    "tidepost": (
        "9b9b4af01adc0bc48ff9f0400bb4ecd145323922", 44, 7942071,
        "f1ade62f377a1a08421527652a88c48d1c2380998cbe4efc87280605e994b0f5",
    ),
    "stillroom": (
        "9ca6e71cb4af5916c2767681366e096d1f9e8b2a", 30, 349459,
        "4f837fef00738cb7a83c37fd0c84a5a1392a6be6f43793f6985366f60be154da",
    ),
    "little-festive-snake": (
        "5f7bb088507333d0fd97fec75abb485504a058db", 39, 4262890,
        "26a7cb849c9f12f902bd2ec4830eb30c660e1eeffc6faf2b47ca1aca85490f86",
    ),
    "meridian-clock": (
        "b59fba7a6edd89693b79c1ca206e9a35880f5f45", 14, 542014,
        "99d795f4880041b9f6ede1f1d488672c8c89f5e45b98f1e35a5c6da7272342b9",
    ),
    "cineweave": (
        "aaf36865813a093920c30876826dcd65187aafb0", 61, 512356,
        "80e04292046541d83d9f4533d17a7f636140279769d6555eacc57051eb52f0f9",
    ),
    "rough-anime-doodle": (
        "4c988f9922bb47f80ab6ff5d0bafab7bcfe21577", 10, 2327311,
        "de480201b10380a18efa39804f4f90f63aa5caf93646b20ed4c46498bb95f298",
    ),
}


def require(value, detail):
    if not value:
        raise ValueError(detail)


def read_snapshot(slug):
    commit, count, total, tree = PROJECTS[slug]
    prefix = f"{slug}-{commit}/"
    link = f"https://codeload.github.com/MiraPhase/{slug}/zip/{commit}"
    cap = total + 1024 * 1024
    with urlopen(Request(link, headers={"User-Agent": "MiraTakeHome/1"}), timeout=75) as response:
        final = urlsplit(response.geturl())
        require(response.status == 200 and final.scheme == "https"
                and final.hostname == "codeload.github.com", "Unexpected source")
        data = response.read(cap + 1)
    require(len(data) <= cap, "Source archive is larger than expected")
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        entries = [e for e in archive.infolist() if not e.is_dir()]
        require(len(entries) == count and sum(e.file_size for e in entries) == total, "Wrong file count or size")
        payload, seen = {}, set()
        for e in entries:
            require(e.filename.startswith(prefix) and not stat.S_ISLNK(e.external_attr >> 16), "Unexpected entry")
            rel = e.filename[len(prefix):]
            parts = rel.split("/")
            require(all(re.fullmatch(r"[a-zA-Z0-9._-]+", p) and not p.endswith(".")
                        and p.lower() != ".git" for p in parts), "Unexpected path")
            require(rel.casefold() not in seen, "Repeated path")
            seen.add(rel.casefold())
            payload[rel] = archive.read(e)
        h = hashlib.sha256()
        for key in sorted(payload):
            h.update(key.encode("utf-8") + b"\0" + hashlib.sha256(payload[key]).digest())
        require(h.hexdigest() == tree, "Source differs from the recorded version")
    return payload


def save_one(slug, base):
    target = base / slug
    if os.path.lexists(target):
        print(f"EXISTS  {slug}   已有目录或文件，跳过")
        return False
    files = read_snapshot(slug)
    require(shutil.disk_usage(base).free > PROJECTS[slug][2] + 1048576, "Insufficient space")
    # Stage only verified, plain file contents. Do not extract ZIP metadata.
    with tempfile.TemporaryDirectory(prefix=".mira-", dir=base) as tmp:
        stage = Path(tmp) / slug
        stage.mkdir()
        for rel, content in files.items():
            f = stage / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            with f.open("xb") as stream:
                stream.write(content)
            require(f.read_bytes() == content, "File verification failed")
        require(not os.path.lexists(target), "Destination appeared while downloading")
        stage.rename(target)
    print(f"OK      {slug}   {len(files)} files   {PROJECTS[slug][0][:10]}")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*", help="Project names / 项目名")
    parser.add_argument("--to", type=Path, default=Path("Mira-projects"), help="Parent directory / 保存位置")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all", action="store_true", help="Get every snapshot / 下载全部公开源码")
    mode.add_argument("--list", action="store_true", help="List the available projects / 显示清单")
    args = parser.parse_args()
    if args.names and (args.all or args.list):
        parser.error("Use project names, --all or --list separately.")
    if any(n not in PROJECTS for n in args.names):
        parser.error("Unknown project. Run with --list to see available names.")
    if not args.all and not args.names:
        for slug, (sha, count, total, _) in PROJECTS.items():
            print(f"{slug:24} {sha[:10]}   {count:3} files   {total/1048576:.2f} MiB")
        print("Use --all to download. 用 --all 下载全部，或指定单个项目名。")
        return 0
    base = args.to.expanduser().resolve()
    base.mkdir(parents=True, exist_ok=True)
    print(f"Destination / 保存位置  {base}")
    bad = 0
    for slug in (PROJECTS if args.all else dict.fromkeys(args.names)):
        try:
            save_one(slug, base)
        except (OSError, ValueError, zipfile.BadZipFile, EOFError) as err:
            bad += 1
            print(f"FAILED  {slug}   {err}", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

