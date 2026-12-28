"""M3, Chapter 1, Section 4. Carbon in three structures."""

# names
import math
import random

from _m3 import page, says, words
from _m3_01 import balls, diamond, seen, sheet
from _micro import starts

from chb.figlib import FULL, figure
# end

H = 2.55


@figure("m3-01-carbon-three-ways", size=(FULL, H), kind="crystal",
        alt="Three models of carbon. Diamond, a net in space where each ball has four partners. Graphite, three flat sheets of six-sided rings with room between them. Soot, small pieces of sheets that lie in all directions.")
def draw(c):
    page(c, FULL, H)
    s = 13.4 / 3
    for k, (name, what) in enumerate((("diamond", ["four partners each,", "one net in all directions"]), ("graphite", ["three partners each,", "sheet above sheet"]), ("soot", ["small pieces of sheets,", "no common direction"]))):
        m = 0.1 + s * (k + 0.5)
        words(c, m, 6.1, rf"\textbf{{{name}}}")
        words(c, m, 1.2, what)
        if k:
            c.segment((0.1 + s * k, 0.8), (0.1 + s * k, 6.2), color="light", width=0.8)
    balls(c, 0.1 + 0.5 * s, 3.65, [tuple(v - 0.125 for v in p) for p in diamond()], 0.45, 1.95, turn=14, tip=9, r=0.115, bonds=1.5)
    sheets = [p for z, move in ((-2.36, 0), (0, 1), (2.36, 0)) for p in sheet(3.9, 3.1, z, move)]
    balls(c, 0.1 + 1.5 * s, 3.75, sheets, 1.05, 0.42, turn=12, tip=17, r=0.075, bonds=1.1)
    r = random.Random(8)
    for i, (x, y) in enumerate(starts(13, 3.3, 3.3, seed=6, near=0.85)):
        turn, tip = r.uniform(0, 180), r.uniform(20, 80)
        piece = [p for p in sheet(3, 3) if math.hypot(p[0], p[1]) < 2.1]
        balls(c, 0.1 + 2.5 * s - 1.65 + x, 2.05 + y, [seen(p, turn, tip) for p in piece], 1.05, 0.2, turn=0, tip=25, r=0.05, bonds=0.8)
    says(c, 13.35, 0.3, "model, soot drawn as an idea")
