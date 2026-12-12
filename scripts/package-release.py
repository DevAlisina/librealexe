#!/usr/bin/env python3
import argparse
import hashlib
import shutil
import struct
from pathlib import Path
from zipfile import ZipFile

ABIS = {
    "arm64-v8a": (2, 183),
    "armeabi-v7a": (1, 40),
    "x86_64": (2, 62),
}


def package(aar: Path, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    with ZipFile(aar) as archive:
        entries = archive.namelist()
        expected = {f"jni/{abi}/librealexe.so" for abi in ABIS}
        native = [name for name in entries if name.startswith("jni/") and name.endswith(".so")]
        if "AndroidManifest.xml" not in entries or set(native) != expected or len(native) != len(expected):
            raise ValueError("Unexpected Android archive contents")

        for abi, (elf_class, machine) in ABIS.items():
            binary = archive.read(f"jni/{abi}/librealexe.so")
            if (
                len(binary) < 64
                or binary[:4] != b"\x7fELF"
                or binary[4] != elf_class
                or binary[5] != 1
                or struct.unpack_from("<HH", binary, 16) != (3, machine)
            ):
                raise ValueError(f"Invalid shared library for {abi}")
            (output / f"librealexe-{abi}.so").write_bytes(binary)

    shutil.copyfile(aar, output / "librealexe.aar")
    assets = sorted([output / "librealexe.aar", *(output / f"librealexe-{abi}.so" for abi in ABIS)])
    with (output / "SHA256SUMS").open("w", encoding="ascii", newline="\n") as checksums:
        for asset in assets:
            checksums.write(f"{hashlib.sha256(asset.read_bytes()).hexdigest()}  {asset.name}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Package librealexe release assets")
    parser.add_argument("aar", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    package(args.aar, args.output)
