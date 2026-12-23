"""P4, Chapter 10, fig:whl-ten. The part of the hydrogen atoms that goes on with bromine, against bromide per bromine."""

from _p4_10 import BACK, FORWARD, SERIES, UNDER, WIDE, frame, np, page, tint

from chb.figlib import figure

on = lambda q: 100 / (1 + q / 10)                                              # noqa: E731  percent
A, B, _, X = SERIES[1]
LAST = 2 * X[-1] / (B - X[-1])
assert round(LAST) == 16 and round(on(16)) == 38 and on(10) == 50


@figure("p4-10-ten-means-what", size=(WIDE, 2.55), kind="graph",
        alt="The part of the hydrogen atoms that goes on with bromine, in percent, against the hydrogen bromide for each bromine molecule from 0 "
            "to 30. It falls from 100 to 50 at ten to one, to 38 at sixteen to one, and to 25 at thirty to one. The rest goes back.")
def ten(c):
    page(c, WIDE, 2.55)
    f = frame(c, (0, 30), (0, 100), (1.1, 0.95, 8.4, 5.6))
    f.axes("[\\mathrm{HBr}]/[\\mathrm{Br_2}]", "\\%", "", "", xticks=(0, 10, 20, 30), yticks=(0, 25, 50, 75, 100), over=0.25)
    qs = np.linspace(0, 30, 80)
    c.polygon([f(0, 0), *[f(q, on(q)) for q in qs], f(30, 0)], fill=tint(FORWARD, 0.88), color=None, layer=UNDER)
    c.polygon([f(0, 100), *[f(q, on(q)) for q in qs], f(30, 100)], fill=tint(BACK, 0.9), color=None, layer=UNDER)
    f.curve(on, 0, 30, color=FORWARD)
    c.point(f(10, 50), color=FORWARD, r=2.4)
    c.point(f(LAST, on(LAST)), color=FORWARD, r=2.4)
    c.text(f(LAST, on(LAST)), "end of series 1", pos="above right", gap=3, tick=True)
    c.text(f(4.5, 33), "goes on", pos="center", color=FORWARD)
    c.text(f(20, 82), "goes back", pos="center", color=BACK)
