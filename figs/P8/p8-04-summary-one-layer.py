from _p8_04 import ATTRACT, EDGE, FULL, GREY, MARK, OIL, OILEDGE, REPEL, SEAT, TENSION, figure, math, page, pool, quad, soap, spoon, words

COLOURS = "real"


@figure("p8-04-summary-one-layer", size=(FULL, 3.55), kind="story",
        alt="Four panels. A spoon of oil and a pond give the thickness of the film. A wall and a balance give the film pressure and the area for "
            "each molecule. The slope of the tension against the logarithm of the concentration gives the number of molecules at the surface. A "
            "difference of tension from place to place gives a flow.")
def summary(c):
    page(c, FULL, 3.55)
    heads = (("a spoon and a pond", "thickness $h = V/A$"), ("a wall and a balance", r"film pressure $\Pi_\mathrm{f} = \gamma_0 - \gamma$"),
             ("a slope", r"excess $\Gamma$, area $a = 1/(N_\mathrm{A}\Gamma)$"), ("a difference", "flow to the higher tension"))
    for k, (name, gives) in enumerate(heads):
        x, y = 0.2 + 6.75 * (k % 2), 4.75 - 4.55 * (k // 2)
        c.rounded_rect(x, y, x + 6.35, y + 4.15, 0.15, color=GREY, width=0.7)
        words(c, x + 0.25, y + 3.78, f"{k + 1}. {name}", pos="right", colour=EDGE)
        words(c, x + 3.17, y + 0.38, gives)
        if k == 0:
            pool(c, x + 0.3, y + 0.8, x + 6.05, y + 1.75)
            quad(c, x + 0.9, y + 1.75, x + 5.4, y + 1.87, OIL, 0.1, MARK)
            spoon(c, x + 2.6, y + 2.75, 0.9)
            c.arrow((x + 2.6, y + 2.35), (x + 2.6, y + 1.95), color=OILEDGE, width=1.2)
        elif k == 1:
            pool(c, x + 0.3, y + 0.8, x + 6.05, y + 1.75)
            for i in range(13):
                soap(c, (x + 0.5 + 0.25 * i, y + 1.72), 90, 0, 0.6, 0.09, corners=6)
            quad(c, x + 3.7, y + 1.45, x + 3.85, y + 2.6, REPEL, 0, MARK)
            c.arrow((x + 4.7, y + 2.15), (x + 3.92, y + 2.15), color=ATTRACT, width=2.4)
            words(c, x + 5.35, y + 2.15, "push")
        elif k == 2:
            c.arrow((x + 1.0, y + 0.85), (x + 1.0, y + 3.4), width=1.0)
            c.arrow((x + 1.0, y + 0.85), (x + 5.6, y + 0.85), width=1.0)
            words(c, x + 0.6, y + 2.9, r"$\gamma$")
            words(c, x + 5.85, y + 0.95, r"$\ln c$")

            def at(u, v):
                return x + 1.0 + 1.0 * u, y + 0.85 + 0.052 * (v - 28)

            c.segment(at(0.35, 75.66 - 16.89 * 0.35), at(math.log(8.3), 75.66 - 16.89 * math.log(8.3)), color=REPEL, width=1.8)
            for u, v in TENSION:
                c.point(at(math.log(u), v), color=EDGE, r=1.8)
        else:
            pool(c, x + 0.3, y + 0.8, x + 6.05, y + 2.1)
            for i in range(9):
                soap(c, (x + 0.55 + 0.23 * i, y + 2.07), 90, 0, 0.5, 0.09, corners=6)
            c.arrow((x + 2.7, y + 2.4), (x + 4.4, y + 2.4), color=ATTRACT, width=2.4)
            c.arrow((x + 2.7, y + 1.8), (x + 5.3, y + 1.8), color=SEAT, width=2.0)
            words(c, x + 1.45, y + 3.1, r"$\gamma$ small", colour=GREY)
            words(c, x + 4.9, y + 3.1, r"$\gamma$ large", colour=ATTRACT)
            words(c, x + 3.2, y + 1.3, "the surface runs", colour=SEAT)
