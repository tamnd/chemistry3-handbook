"""F2, Chapter 9, fig:tlc-lab-ten-plates-truth. What was in the flask when each of the ten plates was made."""

from _f2_09_labs import plates, shares

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LINES = (("S", "ink", None), ("X", "#A1381B", "dashed"), ("P", "accent", None))


@figure("f2-09-lab-ten-plates-truth", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Computed shares in the flask over 180 minutes. The starting substance S falls from 100 percent to nearly nothing. The substance X rises to 28 percent at about 25 minutes and falls again. The product P rises to 99 percent. The letters of the ten plates stand above their times.")
def truth(c):
    f = ph.Frame(c, (0, 180), (0, 100))
    f.axes("", "", xticks=[0, 30, 60, 90, 120, 150, 180], yticks=[0, 20, 40, 60, 80, 100], over=(4, 3))
    ts = [1.5 * i for i in range(121)]
    for name, colour, dash in LINES:
        ys = [100 * shares(t)[name] for t in ts]
        c.path([f(t, y) for t, y in zip(ts, ys, strict=True)], color=colour, width=1.5, **({"dash": dash} if dash else {}))
        for t, *_ in plates().values():
            f.point(t, 100 * shares(t)[name], color=colour, r=1.8)
    for letter, (t, *_) in plates().items():
        c.text(f(t, 108), letter, gap=0, size="footnotesize")
    c.text(f(90, -19), "time (min)", gap=0, size="footnotesize")
    c.text(f(-3, 119), "plate, and share (percent)", pos="right", gap=0, size="footnotesize")
    c.text(f(142, 88), "P", gap=0)
    c.text(f(36, 45), "S", gap=0)
    c.text(f(24, 34), "X", gap=0, color="#A1381B")
