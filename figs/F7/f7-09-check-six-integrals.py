"""F7, Chapter 9, fig:see-check-six. Six patterns on a square, for the check."""

from _f7 import page
from _f7_09 import sign, tiles

from chb.figlib import FULL, figure

SIX = (("y", lambda x, y: y), ("xy\\,(x^2 - y^2)", lambda x, y: x * y * (x * x - y * y)), ("x^2 + y^2 - \\tfrac23", lambda x, y: x * x + y * y - 2 / 3),
       ("x + y", lambda x, y: x + y), ("(x + 1)^2", lambda x, y: (x + 1) ** 2), ("x^2 y", lambda x, y: x * x * y))
SIGNS = {0: [(-.5, .6), (.5, .6), (-.5, -.6), (.5, -.6)], 1: [(.85, .42), (.42, .85), (-.42, .85), (-.85, .42), (-.85, -.42), (-.42, -.85), (.42, -.85), (.85, -.42)],
         2: [(0, 0), (.8, .8), (-.8, .8), (-.8, -.8), (.8, -.8)], 3: [(.55, .55), (-.55, -.55)], 4: [(.6, .5), (.6, -.5)], 5: [(.75, .65), (-.75, .65), (.75, -.65), (-.75, -.65)]}


@figure("f7-09-check-six-integrals", size=(FULL, 3.35), kind="drawing",
        alt="Six squares with patterns. A is y: plus above, minus below. B is x y times x squared minus y squared: eight parts with plus and minus in turn. C is x squared plus y squared minus two thirds: minus in the middle and plus at the corners. D is x plus y: plus at the upper right, minus at the lower left. E is x plus one, squared: plus everywhere and largest at the right. F is x squared times y: plus at the upper corners, minus at the lower ones.")
def six(c):
    page(c, FULL, 3.35)
    for k, (name, f) in enumerate(SIX):
        x, y = 2.35 + 4.4 * (k % 3), 6.3 - 4.15 * (k // 3)
        tiles(c, (x, y), f, 1.25, 16)
        for a, b in SIGNS[k]:
            sign(c, (x + 1.25 * a, y + 1.25 * b), f(a, b) > 0, 0.12)
        c.text((x - 1.65, y + 1.05), "ABCDEF"[k])
        c.label((x, y - 1.7), name, pos="center")
    n = 200
    sums = [sum(f(-1 + (2 * i + 1) / n, -1 + (2 * j + 1) / n) for i in range(n) for j in range(n)) * 4 / n / n for _, f in SIX]
    assert [abs(s) < 1e-3 for s in sums] == [True, True, True, True, False, True]
