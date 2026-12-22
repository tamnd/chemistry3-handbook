"""F1, Chapter 11, fig:cha-prob-carbon. The number of carbon-13 atoms in molecules of growing size."""

from _f1_11 import C13, HEAVY, LIGHT, binomial
from _f1_11b import bars

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

WANT = {50: ["58.7", "31.4", "8.3", "1.4"], 94: ["36.7", "37.0", "18.4", "6.1", "1.5"],
        200: ["11.9", "25.4", "27.1", "19.2", "10.1", "4.2"], 500: ["0.5", "2.6", "6.9", "12.4", "16.4", "17.5"]}


@figure("f1-11-prob-carbon", size=(FULL, 2.1), aspect="auto", panels=4, share=False, kind="graph",
        alt="Four bar charts of the share of molecules with 0, 1, 2 and more atoms of carbon-13. With 50 carbon atoms the bar at 0 is the highest, 59 percent. With 94 the bars at 0 and 1 are "
            "equal, 37 percent. With 200 the bar at 2 is the highest, 27 percent. With 500 the bars form a hill around 5, and the bar at 0 is nearly gone.")
def prob_carbon(*panels):
    for c, (n, want) in zip(panels, WANT.items(), strict=True):
        got = [100 * x for x in binomial(n, C13)[:13]]
        assert [f"{x:.1f}" for x in got[:len(want)]] == want and (n != 500 or max(got) == got[5])
        c.caption = f"{n} C atoms"
        pl.plot_frame(c, -0.7, 12.7, 0, 62, x="", y=r"\text{share, percent}" if n == 50 else "", xticks=(0, 5, 10), yticks=(0, 20, 40, 60), grid=False)
        bars(c, got, lambda k: LIGHT if k == 0 else tint(HEAVY, 0.2))
