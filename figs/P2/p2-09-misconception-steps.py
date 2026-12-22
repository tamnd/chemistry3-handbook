"""P2, Chapter 9, fig:buf-misconception-steps. How much each millimole of strong acid lowers the pH of one buffer."""

from _p2_09 import ethanoate

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

PH = [ethanoate(10, 10, -k) for k in range(13)]
FALL = [a - b for a, b in zip(PH, PH[1:])]
assert [round(f, 2) for f in FALL] == [0.09, 0.09, 0.09, 0.10, 0.11, 0.12, 0.15, 0.20, 0.31, 0.76, 0.75, 0.29], FALL


@figure("p2-09-misconception-steps", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="Twelve bars, one for each millimole of strong acid that goes into 100 mL with 10 mmol of ethanoic acid and 10 "
            "mmol of ethanoate. The first bars are 0.09 high. The bars grow slowly to 0.20 at the eighth millimole, then "
            "0.31, 0.76 and 0.75 at the ninth, tenth and eleventh, and 0.29 at the twelfth. No bar is zero.")
def misconception_steps(c):
    pl.plot_frame(c, 0, 13, 0, 0.9, x="\\mathrm{millimole}", y="\\mathrm{fall\\ of\\ the\\ pH}",
                  xticks=range(1, 13), yticks=(0, 0.2, 0.4, 0.6, 0.8), yticklabels=("0", "0.2", "0.4", "0.6", "0.8"))
    for k, f in enumerate(FALL, 1):
        c.path([(k - 0.36, 0), (k + 0.36, 0), (k + 0.36, f), (k - 0.36, f)], closed=True, color="ink", width=0.7,
               fill=tint("#1F6F6B", 0.45) if k < 9 else tint("#C4203A", 0.45))
        c.label((k, f), f"{f:.2f}", pos="above", tick=True, gap=2)
