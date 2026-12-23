"""P3, Chapter 13, fig:sqz-misconception-system-wants. The valley before and right after a squeeze."""

from _p3_13 import AMMO, ATM, FEED, HOT, ROSE, SKY, page, ph, settle, valley, words

from chb.figlib import FULL, figure

COLOURS = "real"
X100, X200 = (settle(*FEED, HOT, p * ATM) for p in (100, 200))
assert round(X100, 2) == 0.28 and round(X200, 2) == 0.41
XS = [k / 200 for k in range(171)]


@figure("p3-13-misconception-system-wants", size=(FULL, 2.9), kind="graph",
        alt="Two panels with the Gibbs energy along the reaction at 450 degrees Celsius. Before, at 100 atmospheres, a ball "
            "lies at the lowest point at 0.28 mol. Right after the squeeze to 200 atmospheres the lowest point is at 0.41 "
            "mol, and the ball, still at 0.28, is on a slope. An arrow points down to the right.")
def misconception_system_wants(c):
    page(c, FULL, 2.9)
    for x0, p, title in ((0.9, 100, "before: 100 atm"), (7.5, 200, "right after: 200 atm")):
        f = ph.Frame(c, (0, 0.85), (-13, 3), box=(x0, 1.05, x0 + 4.6, 6.0))
        f.axes("\\xi", "G", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=())
        g = lambda x, p=p: valley(x, HOT, p * ATM)
        c.path([f(x, g(x)) for x in XS if g(x) <= 3], color=SKY if p == 100 else ROSE, width=2.0)
        low = X100 if p == 100 else X200
        c.segment(f(low, -13), f(low, g(low)), color="muted", width=0.8, dash="dashed")
        q = f(X100, g(X100))
        c.circle((q[0], q[1] + 0.17), 0.17, fill=AMMO, color="ink", width=0.6)
        words(c, (x0 + 2.5, 6.75), title, color="mutedtext")
        if p == 200:
            c.arrow((q[0] + 0.35, q[1] + 0.28), (q[0] + 1.1, q[1] + 0.02), color=AMMO, width=1.6)
            words(c, f(X200, -12.2), "lowest point", pos="right", color="mutedtext", gap=3)
        else:
            words(c, f(X100, -12.2), "at rest", pos="right", color="mutedtext", gap=3)
