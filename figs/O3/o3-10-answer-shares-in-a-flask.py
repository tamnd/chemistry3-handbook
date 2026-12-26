"""O3, Chapter 10, fig:may-answer-shares. The shares of the cation in the two flasks."""

from _o3_10 import GREY, IN, OUT, PURPLE, at, page, partner, tint, words

from chb.figlib import FULL, figure

H = 1.9
E = -4.72


def shares(chloride, bromide):
    r = [chloride * 10 ** at(partner("chloride"), E), bromide * 10 ** at(partner("bromide"), E), 10 ** at(partner("water"), E)]
    return [v / sum(r) for v in r]


@figure("o3-10-answer-shares-in-a-flask", size=(FULL, H), kind="graph",
        alt="Two bars of full length. Flask A: chloride 52 percent, bromide 47 percent, water 1 percent. Flask B: chloride 1 percent, bromide 99 percent, water 0.2 percent.")
def bars(c):
    page(c, FULL, H)
    for y, t, amounts in ((3.1, "flask A", (0.10, 0.010)), (1.45, "flask B", (0.010, 0.10))):
        words(c, 1.5, y, t, pos="left")
        x = 1.75
        row = shares(*amounts)
        for v, ink, name in zip(row, (PURPLE, OUT, IN), ("chloride", "bromide", "water"), strict=True):
            w = 9.2 * v
            c.polygon([(x, y - 0.35), (x + w, y - 0.35), (x + w, y + 0.35), (x, y + 0.35)], color="white", width=0.5, fill=tint(ink, 0.35 if name == "water" else 0.7))
            if v > 0.1:
                words(c, x + w / 2, y, rf"{name} {100 * v:.0f}\,\%", ink)
            x += w
        small = f"chloride {100 * row[0]:.0f}\\,\\%, " if row[0] < 0.1 else ""
        words(c, 13.3 if small else 11.1, y - (0.7 if small else 0), small + f"water {100 * row[2]:.1g}\\,\\%", GREY, "left" if small else "right")
