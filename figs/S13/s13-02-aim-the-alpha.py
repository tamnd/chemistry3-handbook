"""S13, Chapter 2, fig:foi-aim. Six starts and the six ways past a nucleus, each computed step by step. The still twin of the
moving figure interactive/aim-the-alpha. The unit is the distance where a head-on particle turns back."""

from _s13_02 import BACKWAY, PROTON, WAY, alpha, clip, way

from chb.figlib import FULL, figure

AIM = (3.4, 1.2, 0.65, 0.35, 0.15, 0.0)
WORDS = (17, 45, 75, 110, 147, 180)            # degrees
WAYS = [way(p if p else 1e-4) for p in AIM]
assert all(abs(t - w) < 1.5 for (_, t), w in zip(WAYS, WORDS))


@figure("s13-02-aim-the-alpha", size=(FULL, 2.5), kind="drawing",
        alt="Six ways of an alpha particle past a nucleus. The farther the first straight line passes from the nucleus, the less "
            "the particle turns: 17 degrees for the farthest, then 45, 75, 110 and 147 degrees. The one that is aimed at the "
            "middle stops in front of the nucleus and goes straight back, 180 degrees.")
def aim(c):
    x0, x1, y0, y1 = -6.0, 6.0, -0.9, 4.9
    c.view(x0, x1, y0, y1)
    for (line, turn), words in zip(WAYS, WORDS):
        q = clip(line, x0 + 0.45, x1 - 0.8, y0, 3.3 if words == 45 else y1 - 0.45)
        back = turn > 90
        if words == 180:
            c.arrow((x0 + 0.45, 0), (-1.0, 0), color=BACKWAY, width=1.3)
            c.arrow((-1.0, -0.12), (x0 + 1.2, -0.12), color=BACKWAY, width=1.3)
            c.text((x0 + 1.4, -0.2), "180°", pos="below", gap=2, color=BACKWAY)
            continue
        c.path(q[::6] + [q[-1]], color=BACKWAY if back else WAY, width=1.3 if back else 1.0, arrow="->")
        c.text(q[-1], f"{words}°", pos="above" if back or words > 40 else "right", gap=3, color=BACKWAY if back else "ink")
    for p in AIM:
        alpha(c, x0 + 0.25, p, 0.1)
    c.circle((0, 0), 0.12, fill=PROTON, color="white", width=0.6)
    c.text((0.15, -0.05), "nucleus", pos="below right", gap=3)
