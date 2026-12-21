"""Stage a HEMTT build with losslessly compressed Creator DLC terrains."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import lzma
from pathlib import Path
import shutil
import struct
import subprocess
import tomllib
import zlib


ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / ".hemttout" / "packed"


def pack(source):
    # YFW1: decoded length and CRC32 (little endian), then raw LZMA2.
    # The decoder uses the same fixed dictionary and bounds the output size.
    data = source.read_bytes()
    if data[:4] not in (b"ACRE", b"8WVR") or len(data) > 128 * 1024**2:
        raise ValueError(f"Unsupported terrain: {source}")
    header = struct.pack("<4sII", b"YFW1", len(data), zlib.crc32(data))
    payload = lzma.compress(
        data, format=lzma.FORMAT_RAW,
        filters=[{"id": lzma.FILTER_LZMA2, "preset": 6, "dict_size": 8 * 1024**2}],
    )
    (STAGE / source.relative_to(ROOT)).write_bytes(header + payload)
    print(f"{source.name}: {len(data)} -> {len(header) + len(payload)} bytes", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["build", "release"])
    args = parser.parse_args()

    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True)
    for folder in (".hemtt", "addons", "include", "extras"):
        shutil.copytree(ROOT / folder, STAGE / folder)
    shutil.copytree(ROOT / "optionals", STAGE / "optionals", ignore=shutil.ignore_patterns("*.fakewrp"))
    with (ROOT / ".hemtt/project.toml").open("rb") as config:
        includes = tomllib.load(config)["files"]["include"]
    for pattern in includes:
        if pattern.startswith("extras/"):
            continue  # Already staged as a directory.
        for source in ROOT.glob(pattern):
            shutil.copy2(source, STAGE)

    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(pack, (ROOT / "optionals").rglob("*.fakewrp")))
    flags = ["--no-archive"] if args.command == "release" else []
    subprocess.run(["hemtt", args.command, *flags], cwd=STAGE, check=True)


if __name__ == "__main__":
    main()
