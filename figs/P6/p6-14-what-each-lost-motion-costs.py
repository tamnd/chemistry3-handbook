"""P6, Chapter 14, fig:top-lost-motions. Turns before the touch, turns at a stiff top, and the price of the loss for five kinds of partners."""

from _p6_14 import BACK, ENERGY, FULL, GREY, log10, MANY, MARK, page, rect, SMALL, tint, WAY, words

from chb.figlib import figure


@figure("p6-14-what-each-lost-motion-costs", size=(FULL, 3.2), kind="drawing",
        alt="Five rows: two atoms, atom and bent molecule, two lines, line and bent, two bent. Blue rings count the turns before, "
        "brown rings those at a stiff top. A bar on powers of ten gives the price, from 1 up to between 240 and two million.")
def f(c):
    page(c, FULL, 3.2)
    kinds = (("atom + atom", 0, 2), ("atom + bent", 3, 3), ("line + line", 4, 3), ("line + bent", 5, 3), ("bent + bent", 6, 3))
    for x, s in ((0.3, "partners"), (3.05, "turns before"), (5.6, "at a stiff top"), (8.3, "price of the loss")):
        words(c, x, 7.6, s, pos="right", size=SMALL, color=GREY)
    c.segment((0.3, 7.25), (13.1, 7.25), width=0.9)
    at = lambda v: 8.3 + 0.68 * log10(v)
    for p in range(0, 7, 2):
        c.segment((at(10**p), 1.35), (at(10**p), 7.1), color=tint(GREY, 0.7), width=0.6, layer=BACK)
        words(c, at(10**p), 1.0, f"$10^{{{p}}}$" if p else "1", size=SMALL)
    for i, (name, before, after) in enumerate(kinds):
        y = 6.6 - 1.1 * i
        lost = before + 2 - after
        assert lost == (0, 2, 3, 4, 5)[i]
        words(c, 0.3, y, name, pos="right")
        for j in range(before + 2):
            new = j >= before
            c.circle((3.25 + 0.27 * j, y), 0.11, color=MANY if new else WAY, width=1.3, fill="white" if new else tint(WAY, 0.5), layer=MARK)
        for j in range(after):
            c.circle((5.9 + 0.3 * j, y), 0.11, color=MANY, width=1.3, fill="white", layer=MARK)
        if lost:
            rect(c, at(3**lost), y - 0.2, at(18**lost), y + 0.2, color=ENERGY, fill=ENERGY, k=0.6, width=0.9)
        else:
            c.segment((at(1), y - 0.25), (at(1), y + 0.25), color=ENERGY, width=2.4)
        words(c, 7.35, y, f"$-{lost}$" if lost else "0", color=ENERGY)
    assert f"{3**5} {18**5 / 1e6:.1f}" == "243 1.9"
    words(c, 0.3, 0.45, "filled: turns of the partners, open: turns of the pair", pos="right", size=SMALL, color=GREY)
    words(c, 13.1, 0.45, "a factor of 3 to 18 for each", pos="left", size=SMALL, color=ENERGY)
