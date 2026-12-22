"""P1, Chapter 2, fig:mol-mole-or-mass. One mole of three things, and 100 g of the same three."""

from _p1_02 import MARK, MOLE, NA, tint

from chb.figlib import FULL, figure

NAMES = ("water", "salt", "sugar")


@figure("p1-02-mole-or-mass", size=(FULL, 1.95), panels=2, kind="graph",
        alt="Two groups of bars. Left, one mole of each: the masses are 18.0 g for water, 58.4 g for salt and 342.3 g "
            "for sugar, and the number is the same. Right, 100 g of each: the numbers are 33.4, 10.3 and 1.76 times "
            "ten to the 23, and the mass is the same.")
def mole_or_mass(left, right):
    count = {n: 100 / MOLE[n] * NA / 1e23 for n in NAMES}
    for c, title, value, words, colour in (
            (left, "one mole of each: the mass", MOLE, "{:.1f} g", tint("ink", 0.62)),
            (right, "100 g of each: the number", count, None, tint(MARK, 0.45))):
        c.view(-2.0, 10.6, -0.4, 4.6)
        c.text((-1.9, 4.2), title, pos="right", gap=0)
        top = max(value[n] for n in NAMES)
        for i, n in enumerate(NAMES):
            y, long = 2.9 - 1.25 * i, 6.0 * value[n] / top
            c.polygon([(0, y - 0.36), (long, y - 0.36), (long, y + 0.36), (0, y + 0.36)], fill=colour, width=0.7)
            c.text((-0.15, y), n, pos="left")
            if words:
                c.text((long + 0.1, y), words.format(value[n]), pos="right")
            else:
                c.label((long + 0.1, y), f"{value[n]:.3g}\\times 10^{{23}}", pos="right")
        c.segment((0, -0.2), (0, 3.5), width=0.9)
