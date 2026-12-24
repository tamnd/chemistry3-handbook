"""B1, Chapter 6, fig:hbn-switch. All residues of haemoglobin without and with oxygen (2DN2, 2DN1), seen along the axis from the side of
the β chains. The moving figure is interactive/two-shapes-of-blood."""

from _b1 import page
from _b1_06 import ALPHA, BETA, BRIGHT, IRON, words
from _b1_06_space import shape
from chb.figlib import FULL, figure, tint

H = 3.0
K = 0.088                       # cm for 1 Å


@figure("b1-06-two-shapes-switch", size=(FULL, H), kind="molecule-3d",
        alt="Two clouds of small balls, one ball for each residue. Left, without oxygen, T: two pale alpha chains and two dark beta chains stand round a middle, with a wide gap between the beta chains. Right, with oxygen, R: the lower pair has turned and the gap between the beta chains is narrow. Four flat red haems with an iron atom lie in the chains.")
def f(c):
    page(c, FULL, H)
    for k, (which, name) in enumerate((("T", "without oxygen, T"), ("R", "with oxygen, R"))):
        s, x, y = shape(which), 3.4 + 6.7 * k, 4.0
        balls = [(p[2], ch, p) for ch, row in s["balls"].items() for p in row.values()]
        for z, ch, p in sorted(balls, key=lambda b: b[0]):
            colour = ALPHA if ch in "AC" else BETA
            deep = min(0.75, max(0.0, 0.40 - z / 60))
            c.circle((x + K * p[0], y + K * p[1]), 0.135, n=12, fill=tint(colour, deep + (0.15 if ch in "AC" else 0)), color="white", width=0.3)
        for iron, *ring in s["haems"].values():
            c.polygon([(x + K * p[0], y + K * p[1]) for p in ring], fill=tint(BRIGHT, 0.35), color=BRIGHT, width=0.9)
            c.circle((x + K * iron[0], y + K * iron[1]), 0.1, fill=IRON, color="white", width=0.5)
        words(c, (x, 0.65), name, "center", "ink")
    for x, colour, name in ((3.9, tint(ALPHA, 0.3), r"$\alpha$ chain"), (6.0, BETA, r"$\beta$ chain"), (8.1, BRIGHT, "haem")):
        c.circle((x, 0.2), 0.12, fill=colour, color=None)
        words(c, (x + 0.12, 0.2), name)
