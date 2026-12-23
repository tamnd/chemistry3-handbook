"""Q1, Chapter 5, fig:hat-two-nuclei-break-it. Lines of equal potential energy of an electron around one proton and around two at the distance 106 pm."""

from _q1_05 import GREY, INK, KINETIC, POTENTIAL, PULL, WIDE, np, page, pl, proton, text, tint

from chb.figlib import BACK, figure

H = 2.6
LEVELS = (-25, -30, -38, -50, -75)                            # eV
GAP, K = 0.106, 24.0                                              # nm, and cm for one nm


@figure("q1-05-two-nuclei-break-it", size=(WIDE, H), kind="graph",
        alt="Left, one proton with five circles around it. Right, two protons: close to each one the lines are nearly circles, farther out one line goes around both. A dashed red circle around the left proton crosses several of the "
            "lines.")
def lines(c):
    page(c, WIDE, H)
    y0 = 3.65
    for x0, places in ((1.9, (0.0,)), (7.2, (-GAP / 2, GAP / 2))):
        v = lambda x, y, places=places: -sum(PULL / (np.hypot(x - a, y) + 1e-9) for a in places)
        for i, e in enumerate(LEVELS):
            for q in pl.contour(v, (-0.15, 0.15, -0.11, 0.11), e, 90):
                if len(q) > 3:
                    c.path(np.array([x0, y0]) + K * q, color=tint(POTENTIAL, 0.45 - 0.09 * i), width=0.9 + 0.1 * i, layer=BACK)
        for a in places:
            proton(c, x0 + K * a, y0, r=0.15)
    a = 7.2 - K * GAP / 2
    c.circle((a, y0), K * 0.05, n=100, color=KINETIC, width=1.5, dash="dashed")
    c.circle((1.9, y0), K * 0.05, n=100, color=KINETIC, width=1.5, dash="dashed")
    text(c, 1.9, 0.4, "one proton", INK)
    text(c, 7.2, 0.4, "two protons", INK)
