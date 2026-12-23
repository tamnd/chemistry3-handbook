"""O1, Chapter 10, fig:alk-eight. Eight partners, the two carbon atoms and the sides."""

from _o1_10 import GREY, HIGH, LOW, RIGHT, page, words

from chb.figlib import FULL, figure

H = 3.5
OPEN, BRIDGE, BOTH = ("both sides, and it may move", HIGH), ("two sides", LOW), ("one side", RIGHT)
ROWS = [(r"$\mathrm{HX}$", "X", "H", OPEN), (r"$\mathrm{H_2O}$, acid", "OH", "H", OPEN), (r"$\mathrm{Br_2}$", "Br", "Br", BRIDGE),
        (r"$\mathrm{Br_2}$ in water", "OH", "Br", BRIDGE), (r"$\mathrm{BH_3}$, then $\mathrm{H_2O_2}$", "H", "OH", BOTH),
        (r"$\mathrm{H_2}$ on a metal", "H", "H", BOTH), (r"$\mathrm{MnO_4^{-}}$ or $\mathrm{OsO_4}$", "OH", "OH", BOTH),
        (r"$\mathrm{O_3}$, second step", r"$\mathrm{{=}O}$", r"$\mathrm{{=}O}$", ("cut in two", GREY))]


@figure("o1-10-eight-additions", size=(FULL, H), kind="drawing",
        alt="A table with eight rows: partner, what goes to the better place, what goes to the other place, and the sides. HX: X, H, both sides. Water with acid: OH, H, both sides. "
            "Bromine: Br, Br, two sides. Bromine in water: OH, Br, two sides. Borane, then peroxide: H, OH, one side. Hydrogen on a metal: H, H, one side. "
            "Permanganate or osmium oxide: OH, OH, one side. Ozone: O and O, cut in two.")
def eight(c):
    page(c, FULL, H)
    xs = (0.2, 5.5, 7.8, 9.2)
    top, dy = 7.55, 0.885
    for x, t, pos in ((xs[0], "partner", "right"), (xs[1], "better place", "center"), (xs[2], "other place", "center"), (xs[3], "the two new bonds", "right")):
        words(c, x, 8.1, t, GREY, pos)
    c.segment((0.1, 7.65), (13.36, 7.65), color="muted", width=0.7)
    for k, (partner, better, other, (side, colour)) in enumerate(ROWS):
        y = top - dy * (k + 0.5)
        c.text((xs[0], y), partner, pos="right", gap=0)
        c.text((xs[1], y), better, gap=0)
        c.text((xs[2], y), other, gap=0)
        words(c, xs[3], y, side, colour, "right")
        c.segment((0.1, y - dy / 2), (13.36, y - dy / 2), color="light", width=0.5)
