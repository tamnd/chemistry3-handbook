"""F3, Chapter 8, fig:two-sixteen-of-a-hundred. One hundred comparisons of three samples with three, with a real gap as large as s."""

import random

from _f3_08 import GAP
from _f3_08b import found

from chb.figlib import WIDE, figure

HITS = round(100 * found(3, 1))
assert HITS == 16
PLACES = set(random.Random(16).sample(range(100), HITS))


@figure("f3-08-sixteen-of-a-hundred", size=(WIDE, 1.95), kind="drawing",
        alt="A field of ten by ten squares. Sixteen of them are dark and have a dot, and they have found the gap. The other 84 are pale and say: no difference found.")
def sixteen_of_a_hundred(c):
    for k in range(100):
        x, y = k % 10, 9 - k // 10
        hit = k in PLACES
        c.polygon([(x, y), (x + 0.84, y), (x + 0.84, y + 0.84), (x, y + 0.84)], fill=GAP if hit else "#E4E4E4", color=GAP if hit else "#BBBBBB", width=0.4)
        if hit:
            c.circle((x + 0.42, y + 0.42), 0.15, fill="white", color="white", width=0.2)
    for y, fill, edge, words in ((7.1, GAP, GAP, f"{HITS} find the gap"), (4.4, "#E4E4E4", "#BBBBBB", f"{100 - HITS} write")):
        c.polygon([(11.2, y), (12.04, y), (12.04, y + 0.84), (11.2, y + 0.84)], fill=fill, color=edge, width=0.4)
        if fill == GAP:
            c.circle((11.62, y + 0.42), 0.15, fill="white", color="white", width=0.2)
        c.text((12.5, y + 0.42), words, pos="right", gap=0, color=GAP if fill == GAP else "ink")
    c.text((12.5, 3.55), "``no difference found''", pos="right", gap=0)
    c.text((11.2, 1.4), "The gap is there", pos="right", gap=0, color="muted")
    c.text((11.2, 0.4), "in all 100.", pos="right", gap=0, color="muted")
