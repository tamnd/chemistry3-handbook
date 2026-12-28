"""T4, Chapter 4, Section 5. Ammonia turns liquid in the cold, and the other gases do not. Drawn as an idea."""

import random

from _t4_04 import FAR, FAST, FULL, MASS, ROUND, arrow, figure, page, panel, pt, rect, says, tint, words

H = 2.75


def cloud(c, x0, y0, x1, y1, kinds, seed, r=0.16):
    rnd, put = random.Random(seed), []
    while len(put) < len(kinds):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if all((x - a) ** 2 + (y - b) ** 2 > 0.62**2 for a, b in put):
            put.append((x, y))
            pt.molecule(c, (x, y), kinds[len(put) - 1], r=r, turn=rnd.uniform(0, 180))


@figure("t4-04-cold-takes-it-out", size=(FULL, H), kind="particles",
        alt="Three boxes. First, hot gas after the converter with a few ammonia molecules between hydrogen and nitrogen. Second, in the cold the ammonia molecules come together in drops. Third, the liquid ammonia lies below and leaves, and hydrogen and nitrogen go back.")
def way(c):
    page(c, FULL, H)
    gas = ["H2"] * 9 + ["N2"] * 3
    for k, (title, ink) in enumerate((("hot, after the converter", FAST), ("cold", FAR), ("apart", MASS))):
        x = 0.1 + 4.5 * k
        panel(c, x, 1.2, x + 4.25, 6.85, title, colour=ink)
        if k:
            c.arrow((x - 0.33, 4.0), (x + 0.12, 4.0), width=1.4)
    cloud(c, 0.5, 1.7, 3.95, 6.0, [*gas, "NH3", "NH3", "NH3", "NH3"], 4)
    cloud(c, 5.0, 3.4, 8.45, 6.0, gas, 6)
    c.circle((6.7, 2.4), 0.72, color=FAR, width=0.8, fill=tint(FAR, 0.8))
    for dx, dy, t in ((-0.3, 0.27, 0), (0.33, 0.25, 40), (-0.27, -0.32, 90), (0.33, -0.3, 20)):
        pt.molecule(c, (6.7 + dx, 2.4 + dy), "NH3", r=0.13, turn=t)
    cloud(c, 9.5, 3.4, 12.95, 6.0, gas, 8)
    rect(c, 9.25, 1.35, 13.2, 2.2, colour=FAR, width=0.8, fill=tint(FAR, 0.8))
    for dx, t in ((0.5, 0), (1.45, 50), (2.4, 20), (3.35, 80)):
        pt.molecule(c, (9.25 + dx, 1.78), "NH3", r=0.13, turn=t)
    words(c, 2.2, 0.75, "ammonia between the others")
    words(c, 6.7, 0.75, "ammonia molecules stick")
    words(c, 11.2, 0.75, "gas goes round, liquid leaves", colour=ROUND)
    says(c, 13.3, 0.25, "drawn as an idea")
    arrow(c, [(13.0, 2.8), (9.4, 2.8)], "round")
