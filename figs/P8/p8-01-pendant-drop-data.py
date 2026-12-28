from _p8 import EDGE, GREY, OILEDGE, STRUT, page
from _p8_drop import table

from chb.figlib import FULL, MAIN, figure
from chb.figlib import physics as ph


@figure("p8-01-pendant-drop-data", size=(FULL, 2.9), kind="graph",
        alt="Two plots of tension against time in minutes. Left, clean water: a few jumping points near 40, a flat group at 55, then a "
            "long flat group at 75, a little above the grey line at 73. Right, the drop with oily tails: it grows "
            "from 34 to 52 and then falls slowly to 45.")
def pendant(c):
    page(c, FULL, 2.9)
    clean, tails = table("hanging-drops", "extract", "water.csv"), table("hanging-drops", "extract", "soap.csv")
    assert len(clean) == 273
    lost = 0
    for rows, x0, x1, end, step, colour, words in ((clean, 1.3, 6.4, 25, 5, EDGE, "clean water"),
                                                   (tails, 7.9, 13.0, 50, 10, OILEDGE, "molecule with an oily tail")):
        f = ph.Frame(c, (0, end), (20, 90), box=(x0, 1.25, x1, 6.3))
        f.axes("", "", xticks=range(0, end + 1, step), yticks=range(20, 91, 10), over=0.12)
        c.path([f(0, 72.74), f(end, 72.74)], color=GREY, width=1.6)
        for q in rows:
            t, g = float(q["t_s"]) / 60, float(q["gamma_mN_m"])
            if g > 90:
                lost += 1
                continue
            c.circle(f(t, g), 0.05, color=colour, width=0.3, fill=colour, layer=MAIN)
        c.text(((x0 + x1) / 2, 6.8), STRUT + words)
        c.text(((x0 + x1) / 2, 0.45), STRUT + "time, minutes")
    assert lost == 7
    c.text((0.1, 6.8), STRUT + "mN/m", pos="right", gap=0)
