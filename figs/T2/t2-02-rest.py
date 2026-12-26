"""T2, Chapter 2, the lab, the wrong idea, a problem and the summary."""

from _t2_02 import AMBER, BACK, BLUE, FULL, GREEN, GREY, MOMENTUM, STILL, flux, hatch, math, page, rect, tint, words

from chb.figlib import figure


@figure("t2-02-lab-draining-sheet", size=(FULL, 3.1), kind="apparatus",
        alt="A ruler lies on two piles of books. A clothes peg holds a square sheet under it, over a flat dish with syrup. Beside it stands a "
            "cup on a pocket scale, and a clock.")
def lab(c):
    page(c, FULL, 3.1)
    c.segment((0.3, 1.2), (13.1, 1.2), color=GREY, width=1.6)
    for x in (0.6, 6.5):
        for k, col in enumerate(("#7A4A2B", "#465B73", "#6B7280", "#4D7C0F", "#7A4A2B")):
            rect(c, x + 0.08 * (k % 2), 1.22 + 0.9 * k, x + 1.6 + 0.08 * (k % 2), 2.10 + 0.9 * k, colour=col, fill=col, k=0.6, width=0.9)
    rect(c, 0.9, 5.74, 7.9, 5.96, colour="#8A6D3B", fill="#E3C878", k=0.3, width=0.9)
    for k in range(1, 34):
        c.segment((0.9 + 0.2 * k, 5.74), (0.9 + 0.2 * k, 5.74 + (0.12 if k % 5 == 0 else 0.07)), color="ink", width=0.4)
    c.polygon([(4.22, 6.3), (4.44, 6.3), (4.50, 4.95), (4.16, 4.95)], color="#8A6D3B", width=1.0, fill="#D9B97A")
    rect(c, 3.23, 2.25, 5.43, 5.1, colour=AMBER, fill=AMBER, k=0.72, width=1.0, layer=BACK)
    c.path([(2.75, 1.65), (2.95, 1.25), (5.75, 1.25), (5.95, 1.65)], color="ink", width=1.4)
    c.polygon([(2.87, 1.42), (2.95, 1.27), (5.75, 1.27), (5.83, 1.42)], color=None, width=0, fill=tint(AMBER, 0.4), layer=BACK)
    words(c, 4.33, 3.7, ["sheet with", "its film"])
    words(c, 4.7, 6.55, "peg", pos="right")
    words(c, 1.3, 6.4, "ruler")
    words(c, 1.4, 0.7, "books")
    words(c, 4.35, 0.7, "flat dish")
    rect(c, 9.0, 1.22, 11.4, 1.75, colour="ink", fill=GREY, k=0.75, width=1.1)
    rect(c, 9.75, 1.36, 10.65, 1.62, colour=GREY, fill=GREEN, k=0.75, width=0.5)
    c.path([(9.35, 3.75), (9.6, 1.8), (10.8, 1.8), (11.05, 3.75)], color=GREY, width=1.5)
    words(c, 10.2, 2.8, "cup")
    words(c, 10.2, 0.7, "scale")
    c.arrow((5.75, 4.3), (9.2, 4.1), color="ink", width=1.0, dash="dashed")
    words(c, 9.35, 4.45, "after its time", pos="right")
    c.circle((12.3, 6.3), 0.62, color="ink", width=1.2, fill="white")
    c.segment((12.3, 6.3), (12.3, 6.75), color="ink", width=1.2)
    c.segment((12.3, 6.3), (12.62, 6.12), color="ink", width=1.2)
    words(c, 11.55, 6.3, "clock", pos="left")


@figure("t2-02-error-thick-is-heavy", size=(FULL, 2.9), kind="story",
        alt="On the left a glass with three layers: oil on top, water, syrup at the bottom. On the right two rows of bars. By density the order is "
            "oil 0.91, water 1.00, syrup 1.29. By viscosity it is water 1, oil 56, syrup 59.")
def heavy(c):
    page(c, FULL, 2.9)
    rows = (("olive oil", GREEN, 0.91, 56), ("water", BLUE, 1.00, 1.0), ("syrup, 60\\% sugar", AMBER, 1.29, 58.5))
    words(c, 6.0, 6.75, "density in kg/L", pos="right")
    words(c, 9.6, 6.75, "viscosity in mPa s", pos="right")
    for k, (name, col, rho, eta) in enumerate(rows):
        y = 4.55 - 1.45 * k
        rect(c, 0.5, y, 2.7, y + 1.45, colour=None, fill=col, k=0.6, width=0, layer=BACK)
        words(c, 2.95, y + 0.72, name, pos="right", colour=col)
        rect(c, 6.0, y + 0.45, 6.0 + 1.7 * rho, y + 1.0, colour=col, fill=col, k=0.35, width=0.8)
        words(c, 6.1 + 1.7 * rho, y + 0.72, f"{rho:.2f}", pos="right")
        rect(c, 9.6, y + 0.45, 9.6 + 0.045 * eta, y + 1.0, colour=col, fill=col, k=0.35, width=0.8)
        words(c, 9.7 + 0.045 * eta, y + 0.72, {1.0: "1", 56: "56"}.get(eta, "59"), pos="right")
    c.path([(0.5, 6.4), (0.5, 1.65), (2.7, 1.65), (2.7, 6.4)], color="ink", width=1.4)
    words(c, 6.0, 1.0, "who lies below", pos="right")
    words(c, 9.6, 1.0, "who runs slowly", pos="right")


@figure("t2-02-problem-honeycomb-of-tubes", size=(FULL, 2.4), kind="drawing",
        alt="Three groups of pipes cut across with the same open area: one pipe, four pipes of half the diameter, and sixteen pipes of a quarter "
            "of the diameter.")
def honeycomb(c):
    page(c, FULL, 2.4)
    for k in range(3):
        n, x, y = 2**k, 2.5 + 4.25 * k, 3.6
        r, step = 1.5 / n, 3.6 / n
        for i in range(n):
            for j in range(n):
                p = (x + step * (i - (n - 1) / 2), y + step * (j - (n - 1) / 2))
                c.circle(p, r, color=STILL, width=1.8, fill=tint(BLUE, 0.78))
        words(c, x, 1.0, ("1 pipe", "4 pipes", "16 pipes")[k])


@figure("t2-02-summary-momentum", size=(FULL, 2.7), kind="story",
        alt="Five small pictures in a row, each with an arrow of momentum. Two plates with a straight profile, a slice with an arrow in and a longer "
            "one out, a film on a wall, a pipe, and a grain that sinks. Under each stands what it teaches.")
def summary(c):
    page(c, FULL, 2.7)
    at = [1.45 + 2.64 * k for k in range(5)]
    for x, name, formula in zip(at, ("two plates", "a slice", "a film", "a pipe", "a grain"),
                                (r"$\tau_\mathrm{s} = \eta\,u/d$", "in, made, out", r"$\bar u \sim \delta^2$", r"$\dot V \sim R^4$", r"$u \sim d^2$")):
        words(c, x, 6.3, name)
        words(c, x, 1.1, formula)
    x = at[0]
    rect(c, x - 1.05, 2.5, x + 1.05, 4.9, colour=None, fill=AMBER, k=0.86, width=0, layer=BACK)
    hatch(c, x - 1.05, 4.9, x + 1.05, 5.15)
    hatch(c, x - 1.05, 2.25, x + 1.05, 2.5)
    c.segment((x - 0.8, 2.5), (x + 0.35, 4.9), color="ink", width=1.5)
    for s in (0.35, 0.7):
        c.arrow((x - 0.8, 2.5 + 2.4 * s), (x - 0.8 + 1.15 * s, 2.5 + 2.4 * s), color="ink", width=0.8)
    flux(c, (x + 0.7, 4.8), (x + 0.7, 2.6), "momentum", width=1.8)
    x = at[1]
    rect(c, x - 1.05, 2.25, x + 1.05, 5.15, colour=None, fill=AMBER, k=0.9, width=0, layer=BACK)
    rect(c, x - 0.3, 2.25, x + 0.2, 5.15, colour=AMBER, fill=AMBER, k=0.6, width=0.9)
    flux(c, (x - 0.85, 4.3), (x - 0.33, 4.3), "momentum", width=1.4)
    flux(c, (x + 0.23, 4.3), (x + 1.0, 4.3), "momentum", width=2.2)
    c.arrow((x - 0.05, 3.9), (x - 0.05, 2.7), color="ink", width=1.4)
    x = at[2]
    rect(c, x - 0.6, 2.25, x + 0.5, 5.15, colour=None, fill=AMBER, k=0.8, width=0, layer=BACK)
    hatch(c, x + 0.5, 2.25, x + 0.8, 5.15)
    c.path([(x - 0.6 + 1.1 * k / 30, 5.0 - 2.0 * (1 - (k / 30) ** 2)) for k in range(31)], color="ink", width=1.5)
    for k in (0, 0.33, 0.66):
        c.arrow((x - 0.6 + 1.1 * k, 5.0), (x - 0.6 + 1.1 * k, 5.0 - 2.0 * (1 - k * k)), color="ink", width=0.8)
    flux(c, (x - 0.4, 2.55), (x + 0.45, 2.55), "momentum", width=1.8)
    x = at[3]
    rect(c, x - 1.05, 2.8, x + 1.05, 4.6, colour=None, fill=BLUE, k=0.88, width=0, layer=BACK)
    hatch(c, x - 1.05, 4.6, x + 1.05, 4.85)
    hatch(c, x - 1.05, 2.55, x + 1.05, 2.8)
    c.path([(x - 0.9 + 1.2 * (1 - (k / 20) ** 2), 3.7 + 0.9 * k / 20) for k in range(-20, 21)], color="ink", width=1.5)
    for s in (-0.5, 0, 0.5):
        c.arrow((x - 0.9, 3.7 + 0.9 * s), (x - 0.9 + 1.2 * (1 - s * s), 3.7 + 0.9 * s), color="ink", width=0.8)
    flux(c, (x + 0.7, 3.8), (x + 0.7, 4.57), "momentum", width=1.8)
    flux(c, (x + 0.7, 3.6), (x + 0.7, 2.83), "momentum", width=1.8)
    x = at[4]
    rect(c, x - 1.05, 2.25, x + 1.05, 5.15, colour=None, fill=BLUE, k=0.9, width=0, layer=BACK)
    c.circle((x, 4.1), 0.3, color="ink", width=1.0, fill=tint(GREY, 0.45))
    c.arrow((x, 3.78), (x, 2.5), color="ink", width=1.5)
    for a in (0, 60, 120, 180):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        flux(c, (x + 0.33 * u[0], 4.1 + 0.33 * u[1]), (x + 0.9 * u[0], 4.1 + 0.9 * u[1]), "momentum", width=1.4)
