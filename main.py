import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "keyframes.jpg")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")

if not os.path.isfile(SRC):
    print(f"missing sheet: {SRC}", file=sys.stderr)
    raise SystemExit(1)
os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, OUT)
print(OUT)
