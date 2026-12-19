"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture (1024x1024 PNG, under 1 MiB) to /output/entry.png.
The picture: a tiny flour-dusted kitchen robot, dough exploded over its head
like a helmet, proudly holding up a lopsided half-burnt smoking sourdough
loaf. Caption: NAILED IT.
"""
import os
import shutil
import sys


def check_png(path: str) -> None:
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"{path} is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"{path} is {width}x{height}, need 1024x1024")
    if os.path.getsize(path) > 1024 * 1024:
        raise SystemExit(f"{path} is over 1 MiB")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    check_png(src)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
