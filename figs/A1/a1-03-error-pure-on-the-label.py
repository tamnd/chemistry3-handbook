"""A1, Chapter 3, fig:std-pan. The label tells what the maker put in. The pan holds the salt and the water that it took up."""

from _a1_03 import STRUT, WRONG, balance, bottle, heap, page

from chb.figlib import FULL, figure

SHOWN, WET = 0.5000, 0.02
assert round(SHOWN * (1 - WET), 3) == 0.490


@figure("a1-03-error-pure-on-the-label", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left, a new bottle with the label 99.9 percent, and a balance with 0.5000 g on it: 0.4995 g of salt. Right, the same bottle after a year, open, and a balance with 0.5000 g: "
            "0.490 g of salt and 0.010 g of water. Blue drops lie between the grains.")
def pan(c):
    page(c, FULL, 2.2)
    c.segment((6.73, 0.3), (6.73, 5.4), color="light", width=1.2)
    for k, x in enumerate((0.1, 7.0)):
        c.polygon([(x, 0.95), (x + 6.35, 0.95), (x + 6.35, 1.1), (x, 1.1)], fill="#D9C7A5", color="#A08A66", width=0.8)
        bottle(c, x + 1.1, 1.1, 1.6, 2.7, ("salt", "99.9 \\%"), fill="#F4F4EF", full=0.8 - 0.35 * k, cap=k == 0)
        z = balance(c, x + 4.35, 1.1, 2.9, "0.5000 g")
        heap(c, x + 4.35, z, 1.7, 0.7, seed=6)
        if k:
            for a, b in ((-0.45, 0.14), (-0.2, 0.3), (0.02, 0.12), (0.22, 0.38), (0.4, 0.15), (-0.05, 0.5)):
                c.circle((x + 4.35 + a, z + b), 0.075, n=18, fill="#7DB7DA", color="#2F6787", width=0.6)
        c.text((x + 3.2, 5.1), STRUT + ("the first day" if k == 0 else "after a year beside the sink"))
        c.text((x + 3.2, 0.45), STRUT + ("salt: 0.4995 g" if k == 0 else "salt: 0.490 g, water: 0.010 g"), color=WRONG if k else "ink")
