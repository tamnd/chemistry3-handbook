"""T3, Chapter 3, fig:cta-in-the-bin. The waste of processes for medicines."""

from _t3 import GONE, GREY, WATER, page, says, tint, words
from _t3_03 import bar

from chb.figlib import figure


@figure("t3-03-what-is-in-the-bin", size=(5.3, 1.9), kind="graph",
        alt="One long bar. Solvent 58 percent, water 28 percent, raw materials 8 percent, the rest 6 percent.")
def bin_(c):
    page(c, 5.3, 1.9)
    k, x, y = 12.6 / 100, 0.4, 2.2
    for name, p, ink in (("solvent", 58, GREY), ("water", 28, WATER), ("raw", 8, GONE), ("rest", 6, None)):
        w = p * k
        if ink == GONE:
            bar(c, x, y, w, 1.1, GONE, hatch=True)
        else:
            c.polygon([(x, y), (x + w, y), (x + w, y + 1.1), (x, y + 1.1)], fill=tint(ink, 0.5) if ink else "white", color=ink or "ink", width=0.8)
        words(c, x + w / 2, y + 1.45, f"{p}\\%")
        if p > 20:
            words(c, x + w / 2, y + 0.55, name)
        else:
            words(c, x + w / 2 + (-0.25 if p == 8 else 0.1), y - 0.4, ["raw", "materials"] if p == 8 else ["rest", ""], line=0.36)
        x += w
    says(c, 13.2, 0.35, "counted in firms that make medicines")
