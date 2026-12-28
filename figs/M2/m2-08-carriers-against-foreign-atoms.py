"""M2, Chapter 8, fig:mse-carriers-share. n = c/2 + sqrt(c^2/4 + n_i^2) for silicon at 300 K, both axes in powers of ten."""

from _m2_08 import ANTI, ELECTRON, FULL, MARK, figure, np, page, pl, say

ATOMS, OWN = 5.0e22, 1.0e10                                            # per cm3


def electrons(share):
    c = share * ATOMS
    return c / 2 + np.sqrt(c * c / 4 + OWN * OWN)


assert abs(electrons(2e-7) / 1e16 - 1) < 1e-6
assert abs(electrons(1e-14) / OWN - 1) < 0.03


@figure("m2-08-carriers-against-foreign-atoms", size=(FULL, 3.0), kind="graph",
        alt="The number of electrons in a cubic centimetre, from ten to the ninth to ten to the eighteenth, against the share of foreign atoms, from ten to the minus fifteenth to ten "
            "to the minus sixth. The curve is flat at ten to the tenth on the left, bends at two parts in ten to the thirteenth and then rises as a straight line. A dot marks one in "
            "five million, with ten to the sixteenth electrons.")
def curve(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (-15, -6), (9, 18), box=(2.0, 1.4, 12.6, 6.6))
    f.axes(x="", y="", xticks=[-15, -13, -11, -9, -7], xticklabels=[rf"$10^{{{k}}}$" for k in (-15, -13, -11, -9, -7)],
           yticks=[10, 12, 14, 16, 18], yticklabels=[rf"$10^{{{k}}}$" for k in (10, 12, 14, 16, 18)])
    xs = np.linspace(-15, -6, 200)
    c.path([f(x, np.log10(electrons(10**x))) for x in xs], color=ELECTRON, width=2.0)
    b = np.log10(OWN / ATOMS)
    c.segment(f(b, 9), f(b, 12.6), color="muted", width=0.8, dash="dashed")
    say(c, f(b, 0)[0], f(0, 13.8)[1], "as many foreign atoms", "as own pairs")
    p = f(np.log10(2e-7), 16)
    c.circle(p, 0.11, color=ANTI, width=1, fill=ANTI, layer=MARK)
    say(c, p[0] - 0.25, p[1] + 0.25, "one in five million", pos="left")
    say(c, f(-14.9, 0)[0], f(0, 10.7)[1], "its own pairs", pos="right")
    say(c, f(-9.2, 0)[0], f(0, 12.4)[1], "one electron from", "each foreign atom", pos="right")
    say(c, 7.3, 0.35, "share of the atoms that are foreign")
    say(c, 0.3, 7.25, "electrons in 1 cm³", pos="right")
