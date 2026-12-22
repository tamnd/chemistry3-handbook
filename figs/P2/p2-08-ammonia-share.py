"""P2, Chapter 8, fig:pro-ammonia-share. The part of the ammonia that has no charge at pH 8.0, against the temperature (bates1949)."""

from _p2_08 import ACID, BASE
from _p2_08_bates import CUT, DEG, LN10, PKA, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def share(pk, p=8.0):
    return 100 / (1 + 10 ** (pk - p))


def line(t):
    """The pKa from the line of the data lab at t degrees Celsius."""
    return -(CUT + SLOPE / (t + 273.15)) / LN10


SEEN = {t: share(pk) for t, pk in zip(DEG, PKA, strict=True)}
assert round(SEEN[5], 1) == 1.2 and round(SEEN[25], 1) == 5.4 and round(SEEN[45]) == 18


@figure("p2-08-ammonia-share", size=(FULL, 2.4), kind="graph",
        alt="The share of ammonia without a charge at pH 8.0 against the temperature from 0 to 50 degrees Celsius. It rises in a curve: 1.2 percent "
            "at 5 degrees, 5.4 at 25 and 18 at 45. The rest is ammonium ions, which stay in the water.")
def ammonia_share(c):
    f = pl.Frame(c, (0, 52), (0, 25), box=(0, 0, 13.0, 7.4))
    f.axes(r"\theta", r"\text{share of }\mathrm{NH_3}", r"^\circ\mathrm{C}", r"\%", xticks=range(0, 51, 10), yticks=range(0, 26, 5), over=0.25)
    c.curve(f.fn(lambda t: share(line(t)), 0, 50, n=120), color=BASE, width=1.7)
    c.points([f(t, y) for t, y in SEEN.items()], color=BASE, r=2.4)
    for t, word in ((5, "1.2"), (25, "5.4"), (45, "18")):
        c.points([f(t, SEEN[t])], color=ACID, r=3.4)
        c.label(f(t, SEEN[t]), word, pos="above left", gap=4, color=ACID)
    c.label((14.6, 5.2), r"\mathrm{NH_3}", pos="right", gap=0, color=BASE)
    c.text((15.9, 5.2), "can leave the water", pos="right", gap=0)
    c.label((14.6, 3.9), r"\mathrm{NH_4^+}", pos="right", gap=0)
    c.text((15.9, 3.9), "stays in it", pos="right", gap=0)
