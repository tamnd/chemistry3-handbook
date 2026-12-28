"""Q2, Chapter 5, fig:sad-root. From the curvature to the number that a program prints."""
from _q2_05 import BAD, FULL, HYBRID, STRUT, bead, figure, frame, lines, np, page

WAVE = 5140.49                      # 1/cm for a curvature of 1 hartree/bohr^2 and a mass of 1 u


@figure("q2-05-square-root-of-minus", size=(FULL, 2.7), kind="graph",
        alt="The printed wavenumber against the curvature. Right of zero a blue line rises like a square root, with a point at 750. Left of zero its mirror image is drawn red and dashed, with a point at 750i. A small curve shows a ball in a hollow on the right and a ball on a hill on the left.")
def chart(c):
    page(c, FULL, 2.7)
    f = frame(c, (-0.055, 0.055), (0, 1400), (1.7, 1.15, 13.0, 6.3))
    f.axes("", "", xticks=(-0.04, -0.02, 0, 0.02, 0.04), yticks=(0, 500, 1000), grid=True, over=0)
    b = np.linspace(0, 0.055, 200)
    v = WAVE * np.sqrt(b)
    c.path(f.pts(b, v), color=HYBRID, width=2.2)
    c.path(f.pts(-b, v), color=BAD, width=2.2, dash="dashed")
    k = (750 / WAVE) ** 2
    assert abs(k - 0.0213) < 5e-5
    for s, color, w, dx in ((1, HYBRID, "750", 0.55), (-1, BAD, "750i", -0.6)):
        c.point(f(s * k, 750), color=color, r=2.6)
        c.text(f(s * k, 750) + (dx, -0.3), STRUT + w, gap=0, color=color, halo=True)
    c.segment(f(0, 0), f(0, 1400), color="ink", width=1.0)
    for s, color, words in ((1, HYBRID, "it swings"), (-1, BAD, "nothing swings")):
        x, y = f(s * 0.0135, 0)[0], 5.35
        t = np.linspace(-1, 1, 30)
        c.path([(x + 0.75 * u, y + s * 0.42 * u * u) for u in t], color=color, width=1.6)
        bead(c, (x, y + 0.17), 0.15)
        c.text((x, y - 0.38 if s > 0 else y - 0.75), STRUT + words, gap=0, color=color, halo=True)
    lines(c, 7.35, 0.4, "curvature, $E_\\mathrm{h}$/bohr², for a moving mass of 1 u")
    lines(c, 1.7, 6.62, "printed number, cm⁻¹", pos="right")
