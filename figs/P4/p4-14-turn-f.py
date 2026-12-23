"""P4, Chapter 14, fig:osc-turn-f. The still picture of the moving figure: three values of f."""

from _p4_14 import FORMED, FULL, frame, noyes, page, trace

from chb.figlib import figure


@figure("p4-14-turn-f", size=(FULL, 2.2), kind="graph",
        alt="Three graphs of the signal against the time. For f of 0.4 it runs to a level line and stays there. For f of 1 it swings with equal sharp "
            "waves. For f of 2.5 it runs to a level line near zero.")
def turn(c):
    page(c, FULL, 2.2)
    for i, (f0, words) in enumerate(((0.4, "rest"), (1.0, "swing"), (2.5, "rest"))):
        x = 1.0 + 4.45 * i
        f = frame(c, (0, 20), (0, 0.6 if i == 0 else 0.4), (x, 1.0, x + 3.3, 4.3))
        top = 0.6 if i == 0 else 0.4
        f.axes("\\tau", "z", "", "", xticks=(0, 10, 20), yticks=(0, top / 2, top), over=0.15)
        run = noyes(f0, 0.3, 0.1, 20, 20)
        trace(c, f, [r[0] for r in run], [r[2] for r in run], color=FORMED, width=1.4)
        c.label((x + 1.75, 5.2), f"f = {f0:g}" + "\\text{: " + words + "}", pos="center")
