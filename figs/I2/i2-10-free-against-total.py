"""I2, Chapter 10, fig:stb-free-total. The free ammonia against all ammonia, for three amounts of nickel(II). The moving figure is
interactive/free-against-total."""
from _i2 import page
from _i2_10 import AMMONIA, HUE, Frame, free_from_totals

from chb.figlib import FULL, figure

H = 3.0
SET = ((0.001, "0.001", HUE[1], (0.108, 0.128)), (0.010, "0.010", HUE[2], (0.150, 0.098)), (0.050, "0.050", HUE[4], (0.165, 0.010)))


@figure("i2-10-free-against-total", size=(FULL, H), aspect="auto", kind="graph", interactive="free-against-total",
        alt="Three curves of the free ammonia over all ammonia, from 0 to 0.20 mol/L. With 0.001 mol/L of nickel the curve lies almost on the thin "
            "line where all is free. With 0.010 it lies lower, and with 0.050 it stays near zero for a long way.")
def free(c):
    page(c, FULL, H)
    f = Frame(c, 1.7, 1.0, 12.9, 6.6, (0, 0.20), (0, 0.20))
    f.axes([0, 0.05, 0.10, 0.15, 0.20], [0, 0.05, 0.10, 0.15, 0.20], xname="all ammonia in mol/L", yname="free ammonia in mol/L",
           xl=["0", "0.05", "0.10", "0.15", "0.20"], yl=["0", "0.05", "0.10", "0.15", "0.20"])
    c.segment(f.at(0, 0), f.at(0.20, 0.20), color="mutedtext", width=0.8)
    assert round(free_from_totals(AMMONIA["Ni"], 0.001, 0.10), 3) == 0.096
    for metal, name, hue, at in SET:
        f.curve(lambda x, m=metal: free_from_totals(AMMONIA["Ni"], m, x) if x else 0.0, n=80, color=hue, width=2.0)
        c.text(f.at(*at), f"nickel {name}", pos="center", gap=0, color=hue, halo=True)
