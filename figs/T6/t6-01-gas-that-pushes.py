"""T6, Chapter 1, section 6. A gas that makes two molecules from one: the same slice gets longer."""

from _t6 import TUBE, mol, page, scatter, says, words
from _t6_01 import FULL, figure, key

H = 2.4


@figure("t6-01-gas-that-pushes", size=(FULL, H), kind="particles",
        alt="Four slices of gas on their way through a tube. Each began with eight A. The first has eight A. In the second two have reacted, it has six A and four B and is longer. The third has four A and eight B, the fourth two A and twelve B. The number of molecules in each centimetre is the same, so the last slice is nearly twice as long as the first.")
def way(c):
    page(c, FULL, H)
    y0, y1, x, unit = 1.6, 3.5, 0.75, 0.243
    for k in range(4):
        a, b = 8 - 2 * k, 4 * k
        w = unit * (a + b)
        for i, p in enumerate(scatter(a + b, x + 0.05, y0 + 0.08, x + w - 0.05, y1 - 0.08, r=0.13, seed=5 + k)):
            mol(c, *p, "A" if i * 11 % (a + b) < a else "B", r=0.13)
        c.segment((x, y0), (x, y1), color="mutedtext", width=0.8, dash="dotted")
        words(c, x + w / 2, 1.15, f"{a + b}")
        c.arrow((x + w / 2 - unit * (a + b) / 4, 3.95), (x + w / 2 + unit * (a + b) / 4, 3.95), width=1.3)
        x += w
    c.segment((x, y0), (x, y1), color="mutedtext", width=0.8, dash="dotted")
    for y in (y0, y1):
        c.segment((0.75, y), (x, y), color=TUBE, width=2.4)
    words(c, 0.75, 4.55, "longer slices, faster gas", pos="right")
    words(c, 0.75, 0.5, "molecules in the slice, from the same eight A", pos="right", colour="mutedtext")
    key(c, 12.3, 5.4, r=0.13)
    says(c, 11.8, 5.6, "model of an ideal gas at one pressure")
