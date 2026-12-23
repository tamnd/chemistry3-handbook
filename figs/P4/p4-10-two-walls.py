"""P4, Chapter 10, fig:whl-map. The border of the model with omega = 4 and tau = 1: branches against pressure."""

from _p4_10 import BACK, FORWARD, WIDE, frame, np, page, tint

from chb.figlib import figure

edge = lambda p: 4 / p**2 + p
assert edge(2) == 3 and edge(1) == 5
ROOT5 = max(np.roots([1, -5, 0, 4]).real)
assert round(ROOT5, 2) == 4.83


@figure("p4-10-two-walls", size=(WIDE, 2.8), kind="phase-map",
        alt="A map with the pressure from 0 to 8 and the branch number from 0 to 8. The border falls to its lowest point at pressure 2 and value 3 and "
            "rises again. Above it: runs away. Under it: quiet. The dashed line at 5 crosses the border at 1 and at 4.83.")
def walls(c):
    page(c, WIDE, 2.8)
    f = frame(c, (0, 8), (0, 8), (1.0, 0.95, 8.9, 6.1))
    ps = np.linspace(0.7341, 7.937, 160)
    ys = [edge(p) for p in ps]
    c.polygon([f(p, min(y, 8)) for p, y in zip(ps, ys, strict=True)], color=tint(BACK, 0.85), fill=tint(BACK, 0.85), width=0.2)
    f.axes("p", "\\beta", "", "", xticks=range(0, 9, 2), yticks=range(0, 9, 2), over=0.25)
    f.curve((ps, ys), color=BACK, width=1.8)
    c.path([f(0, 5), f(8, 5)], color=FORWARD, width=1.1, dash="dashed")
    for p, words, pos in ((1, "1", "below left"), (ROOT5, "4.83", "below right")):
        c.point(f(p, 5), color=FORWARD, r=2.6)
        c.text(f(p, 5), words, pos=pos, gap=4, color=FORWARD, tick=True)
    c.point(f(2, 3), color=BACK, r=2.6)
    c.text(f(2, 3), "lowest point", pos="below right", gap=4)
    c.text(f(3.2, 6.6), "runs away", pos="center", color=BACK)
    c.text(f(5.4, 1.2), "quiet", pos="center", color=FORWARD)
    c.text((10.7, 5.8), "invented", pos="left", gap=0, color="muted")
