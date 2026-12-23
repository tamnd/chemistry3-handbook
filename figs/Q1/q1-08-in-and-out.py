"""Q1, Chapter 8, fig:hli-in-and-out. A tight and a loose cloud with the electrons 1 and 2, and the same exchanged."""

from _q1_08 import INK, NEAR, SQUARE, cloud, electron, math, nucleus, page, text

from chb.figlib import figure

H = 2.5
TIGHT, LOOSE = 2.183, 1.189


@figure("q1-08-in-and-out", size=(NEAR, H), kind="drawing",
        alt="Two drawings with a plus between them. Each has a small dark cloud inside a large light one, with a nucleus in the middle. Left, electron 1 is in the small cloud and electron 2 in the large one. Right, 2 is in the small cloud and 1 in the large one.")
def both(c):
    page(c, NEAR, H)
    y = 3.55
    for x, near, far, words in ((3.2, "1", "2", r"$\mathrm{e}^{-a r_1 - b r_2}$"), (9.6, "2", "1", r"$\mathrm{e}^{-b r_1 - a r_2}$")):
        cloud(c, x, y, LOOSE, 1.75, far=0.04, dark=0.72)
        cloud(c, x, y, TIGHT, 1.75, far=0.06, dark=0.2, n=12, light=0.62)
        nucleus(c, x, y, r=0.11)
        for name, r, turn in ((near, 0.68, 150), (far, 1.72, 35)):
            t = math.radians(turn)
            electron(c, x + r * math.cos(t), y + r * math.sin(t), 0.2, name=name)
        text(c, x, 0.5, words, SQUARE, size="")
    text(c, 6.4, y, "$+$", INK, size="large")
