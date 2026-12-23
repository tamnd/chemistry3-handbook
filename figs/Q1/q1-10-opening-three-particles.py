"""Q1, Chapter 10, fig:ion-opening. A hydrogen atom and the hydrogen molecule ion, 2000 dots each from the exact density, one scale."""

from _q1_10 import BACK, FULL, ION, SQUARE, dots, figure, math, np, page, proton, scale_bar, text

H = 2.75
K = 0.72                                                          # cm for a bohr


@figure("q1-10-opening-three-particles", size=(FULL, H), kind="drawing",
        alt="Two clouds of small purple dots side by side. Left, a round cloud with one dark ball in the middle, thick at the ball and thin outside. Right, a longer cloud with two dark balls, thickest at the balls and still thick between them.")
def opening(c):
    page(c, FULL, H)
    y0 = 3.75
    for x0, R, seed, name, what in ((3.2, 0.0, 5, "hydrogen atom", "one proton, one electron"), (9.7, 2.0, 7, "hydrogen molecule ion", "two protons, one electron")):
        pts = dots(R, 2010, seed)
        inside = [p for p in pts if abs(p[1]) * K < 3.1 and abs(p[0]) * K < 3.7][:2000]
        assert len(inside) == 2000
        for z, y in inside:
            c.circle((x0 + K * z, y0 + K * y), 0.02, n=10, color=None, fill=SQUARE, layer=BACK)
        for z in ((0,) if not R else (-R / 2, R / 2)):
            c.circle((x0 + K * z, y0), 0.19, n=40, color=None, fill="white")
            proton(c, x0 + K * z, y0, 0.15)
        text(c, x0, 0.62, name, size="small")
        text(c, x0, 0.2, what)
    # the share of the dots between the two planes agrees with the table of the data folder
    pts = dots(2.0, 20000, 11)
    assert abs(np.mean(np.abs(pts[:, 0]) < 1) - ION.held(ION.cloud("exact", 2.0), -1, 1)) < 0.012 and math.isclose(2 * ION.BOHR, 105.8, abs_tol=0.1)
    scale_bar(c, 5.75, 1.0, K)
