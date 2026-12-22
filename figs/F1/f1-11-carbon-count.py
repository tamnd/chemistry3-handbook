"""F1, Chapter 11, fig:cha-carbon-count. The lines M, M+1 and M+2 for 1, 10 and 60 carbon atoms."""

from _f1_11 import HEAVY, LIGHT, beside

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

WANT = {1: ("1.1", "0.0"), 10: ("10.7", "0.5"), 60: ("64.3", "20.3")}


@figure("f1-11-carbon-count", size=(FULL, 2.2), aspect="auto", panels=3, share=False, kind="spectrum",
        alt="Three sets of lines, with the line M always at 100. For one carbon atom the line M+1 has 1.1. For ten carbon atoms M+1 has "
            "10.7 and M+2 has 0.5. For sixty carbon atoms M+1 has 64.3 and M+2 has 20.3.")
def carbon_count(*panels):
    for c, (n, want) in zip(panels, WANT.items(), strict=True):
        c.caption = "one carbon atom" if n == 1 else f"{n} carbon atoms"
        got = [1.0, *beside(n)]
        assert tuple(f"{100 * x:.1f}" for x in got[1:]) == want
        pl.plot_frame(c, -0.7, 2.7, 0, 118, x="", y="", xticks=(0, 1, 2), xticklabels=(r"\text{M}", r"\text{M+1}", r"\text{M+2}"), yticks=())
        for i, x in enumerate(got):
            if x > 0.0005:
                c.segment((i, 0), (i, 100 * x), color=LIGHT if i == 0 else HEAVY, width=2.6)
                c.text((i, 100 * x), f"{100 * x:.1f}" if i else "100", pos="above", gap=3, size="footnotesize")
