"""Build images/crush_grid.png from the two SolidWorks views of Crush.

Source: a screenshot with the front view (left) and side view (right) side by side.
    python tools/make_grid.py path/to/Crush.png
"""
import sys
from pathlib import Path
from PIL import Image

SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Pictures/Screenshots/Crush.png"
OUT = Path(__file__).resolve().parent.parent / "images"
SPLIT_X, TOP = 915, 3          # column where the right view starts; thin border rows at top
H, GAP = 700, 14

src = Image.open(SRC).convert("RGB")
w, h = src.size
views = {"crush_front.png": src.crop((0, TOP, SPLIT_X - 1, h)),
         "crush_side.png": src.crop((SPLIT_X, TOP, w, h))}
tiles = []
for name, im in views.items():
    im.save(OUT / name)
    tiles.append(im.resize((round(H * im.width / im.height), H), Image.LANCZOS))

grid = Image.new("RGB", (sum(t.width for t in tiles) + GAP * (len(tiles) - 1), H), "white")
x = 0
for t in tiles:
    grid.paste(t, (x, 0))
    x += t.width + GAP
grid.save(OUT / "crush_grid.png", optimize=True)
print(OUT / "crush_grid.png", grid.size)
