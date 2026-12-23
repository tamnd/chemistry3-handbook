"""P4, Chapter 4, fig:ste-two-streams. H2 and I2 at 700 K with the constants of 1899: the amounts and the two rates."""

from _p4_04 import BACK, FORMED, FORWARD, FULL, USED, np, page, pl, run

from chb.figlib import figure

UNIT = 22.414 / 60                                     # from the units of 1899 to L/(mol s)
K1, KB = 0.172 * UNIT / 2, 0.00310 * UNIT / 2          # L/(mol s), for H2 + I2 <=> 2 HI as written
assert round(K1, 4) == 0.0321 and round(KB * 1e4, 2) == 5.79


def rate(y):
    r = 60 * 1e-3 * (K1 * y[0] ** 2 - KB * y[1] ** 2)  # mmol/(L min)
    return [-r, 2 * r]


T, Y = run(rate, (20.0, 0.0), 240)
FWD, BWD = 60e-3 * K1 * Y[:, 0] ** 2, 60e-3 * KB * Y[:, 1] ** 2
END = np.sqrt(K1 / KB) * Y[-1, 0]
assert abs(Y[-1, 1] - END) < 0.6 and abs(FWD[-1] - BWD[-1]) < 1e-3 and round(BWD[-1], 3) == 0.034


@figure("p4-04-two-streams", size=(FULL, 2.3), kind="graph",
        alt="Left, the amounts: hydrogen and iodine fall from 20 to about 4 millimoles per litre, HI rises from 0 to about 32. Right, the rates: the forward rate falls from 0.77, the backward rate "
            "rises from 0, and they meet at about 0.03 millimoles per litre and minute.")
def streams(c):
    page(c, FULL, 2.3)
    f = pl.Frame(c, (0, 240), (0, 36), box=(1.2, 0.9, 5.7, 5.2))
    f.axes("t", "c", "min", "mmol/L", xticks=(0, 60, 120, 180, 240), yticks=(0, 10, 20, 30), over=0.25)
    f.curve((T[::20], Y[::20, 0]), color=USED)
    f.curve((T[::20], Y[::20, 1]), color=FORMED)
    c.label(f(120, Y[2000, 1]), r"\mathrm{HI}", pos="below", gap=6, color=FORMED)
    c.label(f(120, Y[2000, 0]), r"\mathrm{H_2}\ \text{and}\ \mathrm{I_2}", pos="above", gap=5, color=USED)
    g = pl.Frame(c, (0, 240), (0, 0.85), box=(8.1, 0.9, 12.4, 5.2))
    g.axes("t", "r", "min", r"mmol/(L\ min)", xticks=(0, 60, 120, 180, 240), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.25)
    g.curve((T[::20], FWD[::20]), color=FORWARD)
    g.curve((T[::20], BWD[::20]), color=BACK)
    c.text(g(12, 0.34), "forward", pos="right", gap=5, color=FORWARD)
    c.text(g(112, 0.10), "back", pos="above", gap=16, color=BACK)
    c.arrow(g(108, 0.155), g(100, BWD[1667] + 0.012), color=BACK, width=0.7)
    c.text(g(204, FWD[-1]), "equal", pos="above", gap=5)
