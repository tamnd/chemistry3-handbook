"""P3, Chapter 13, fig:sqz-valley-moves-with-t. The Gibbs energy along the reaction at three temperatures."""

from _p3_13 import ATM, FEED, WARM, dot, page, ph, settle, valley, words

from chb.figlib import FULL, figure

COLOURS = "real"
P0 = 100 * ATM
LOWS = {t: settle(*FEED, t + 273.15, P0) for t in (300, 450, 550)}
assert round(LOWS[450], 3) == 0.279


@figure("p3-13-valley-moves-with-t", size=(FULL, 3.4), kind="graph",
        alt="Three curves of the Gibbs energy of one mole of nitrogen with three moles of hydrogen at 100 atmospheres against "
            "the extent of reaction. At 300 degrees Celsius the lowest point is at 0.68 mol, at 450 degrees at 0.28 and at "
            "550 degrees at 0.13. The valley gets flatter and slides towards the start.")
def valley_moves_with_t(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 1), (-30, 50), box=(1.7, 1.05, 10.4, 7.6))
    f.axes("\\xi", "G - G_\\mathrm{start}", "mol", "kJ", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(-20, 0, 20, 40), yticklabels=("−20", "0", "20", "40"))
    c.segment(f(0, 0), f(1, 0), width=0.7)
    for t, x in LOWS.items():
        T = t + 273.15
        pts = [(k / 400, valley(k / 400, T, P0)) for k in range(401)]
        pts = [q for q in pts if q[1] < 50]
        c.path([f(*q) for q in pts], color=WARM[t], width=1.9)
        dot(c, f(x, valley(x, T, P0)), WARM[t], r=0.11)
        words(c, f(1, min(valley(1, T, P0), 49)), f"{t} °C", pos="right", color=WARM[t], gap=6)
