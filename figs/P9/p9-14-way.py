"""P9, Chapter 14: two photons for one electron, eight for one molecule of oxygen, and the walk of the energy to the trap."""

from _p9_gma import (
    BACK,
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PALE,
    PIGMENT,
    SIDE,
    STAR,
    TRAP,
    WAY,
    K,
    bold,
    card,
    dot,
    figure,
    page,
    photon,
    star,
    tint,
    walk,
    wavy,
    way,
    words,
)

COLOURS = "real"                         # pigments are green, a red photon is red
VOLT = 96.485                            # kJ for a mole of electrons and one volt


def volts(v):
    return ("$+$" if v > 0 else "$-$" if v < 0 else "") + f"{abs(v):.2f}"


@figure("p9-14-two-photons-one-electron", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A map with the potential upside down, low numbers above. An electron goes from water at plus 0.82 volts to a hole at plus 1.25, is lifted by a first photon to minus 0.57, falls to plastocyanin at plus 0.37 and to a second hole at plus 0.57, is lifted by a second photon to minus 1.20, and falls to ferredoxin at minus 0.42 and NADPH at minus 0.32.")
def zigzag(c):
    """P9, Chapter 14, fig:gma-zigzag. The potentials of @sec:psn-two-lifts."""
    page(c, FULL, 3.2)
    x0, x1, low, high = 1.5, 13.0, 0.75, 7.55

    def at(v, s):
        return (x0 + s * (x1 - x0), low + (1.45 - v) / 2.85 * (high - low))

    c.arrow((1.25, 0.4), (1.25, 7.8), color=INK, width=0.9)
    for v in (1.0, 0.5, 0.0, -0.5, -1.0):
        y = at(v, 0)[1]
        c.segment((1.16, y), (1.25, y), color=INK, width=0.6)
        words(c, 1.05, y, f"{v:+.1f}".replace("-", "$-$").replace("+0.0", "0").replace("+", "$+$"), pos="left", size="footnotesize")
        c.segment((1.25, y), (13.2, y), color=PALE, width=0.6, layer=BACK)
    words(c, 1.45, 7.85, "potential in V", pos="right", color=GREY)
    assert round(K / 680 / VOLT, 2) == round(1.25 + 0.57, 2) == 1.82
    p = [at(v, s) for v, s, _, _ in WAY]
    for k in range(len(p) - 1):
        a, b = p[k], p[k + 1]
        if WAY[k + 1][2] > WAY[k][2]:                # a lift
            way(c, (a[0], a[1] + 0.12), (b[0], b[1] - 0.12), color=STAR, width=2.6)
            m = (0.8 * a[1] + 0.2 * b[1]) if WAY[k][2] == 0 else (0.72 * a[1] + 0.28 * b[1])
            star(c, a[0] + 0.55, m, 0.24)
            words(c, a[0] + 0.95, m, ("first", "second")[WAY[k][2]] + " photon", pos="right", color=STAR)
        else:
            wavy(c, (a[0] + 0.3, a[1]), (b[0] - 0.3 if b[0] - a[0] > 1 else b[0] - 0.12, b[1]), color=GREY, turns=max(2, round(3 * abs(b[0] - a[0]) / 2)))
    names = (("water", 0, 0.38), ("hole of photosystem II", 0.25, -0.38), ("", 0, 0), ("plastocyanin", -1.15, -0.35), ("hole of photosystem I", 0.3, -0.38), ("", 0, 0), ("ferredoxin", 0.75, 0.4), (bold("NADPH"), 0.05, -0.4))
    for (x, y), (name, u, v), (volt, _, _, _) in zip(p, names, WAY, strict=True):
        c.segment((x - 0.3, y), (x + 0.3, y), color=INK, width=2.4)
        if name:
            words(c, x + u, y + v, name)
    words(c, p[2][0] - 0.4, p[2][1], volts(WAY[2][0]), pos="left", color=GREY)
    words(c, p[5][0] - 0.4, p[5][1], volts(WAY[5][0]), pos="left", color=GREY)
    dot(c, p[0][0], p[0][1] + 0.0, color=GLOW, r=0.12)
    dot(c, p[-1][0], p[-1][1], color=GLOW, r=0.12)


@figure("p9-14-eight-for-one", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="On the left two molecules of water. Four electrons leave them in four rows, and each row has two stars, one for photosystem II and one for photosystem I. On the right the electrons go into sugar. Below, one molecule of oxygen leaves the water. A line says four times two is eight photons.")
def eight(c):
    """P9, Chapter 14, fig:gma-eight."""
    page(c, FULL, 2.3)
    for y in (4.15, 2.85):
        c.circle((1.3, y), 0.36, color="#7F1D1D", fill=tint("#DC2626", 0.45), width=1.0)
        words(c, 1.3, y, "O")
        for s in (-1, 1):
            c.circle((1.3 + 0.42 * s, y - 0.32), 0.19, color=GREY, fill="white", width=1.0)
            words(c, 1.3 + 0.42 * s, y - 0.32, "H", size="scriptsize")
    words(c, 1.3, 5.2, "2 molecules of water")
    for x, t in ((5.6, "photosystem II"), (9.0, "photosystem I")):
        c.rounded_rect(x - 0.75, 1.75, x + 0.75, 4.85, 0.2, color=PIGMENT, fill=tint(PIGMENT, 0.88), width=1.0, layer=BACK)
        words(c, x, 5.2, t)
    for k in range(4):
        y = 4.45 - 0.75 * k
        dot(c, 3.0, y, color=GLOW, r=0.13)
        way(c, (3.25, y), (5.2, y), color=GREY, width=1.2)
        way(c, (6.0, y), (8.6, y), color=GREY, width=1.2)
        way(c, (9.4, y), (11.1, y), color=GREY, width=1.2)
        for x in (5.6, 9.0):
            star(c, x, y, 0.27)
    words(c, 3.0, 1.55, "4 electrons", color=GLOW)
    words(c, 11.3, 3.33, bold("into sugar"), pos="right", color=DONE)
    way(c, (1.3, 2.1), (1.3, 1.25), color=INK, width=1.4)
    for s in (-1, 1):
        c.circle((1.3 + 0.27 * s, 0.75), 0.33, color="#7F1D1D", fill=tint("#DC2626", 0.45), width=1.0)
        words(c, 1.3 + 0.27 * s, 0.75, "O")
    words(c, 2.1, 0.75, "1 molecule of oxygen", pos="right")
    words(c, 7.1, 0.75, bold("4 electrons, 2 pushes for each: 8 photons"), pos="right", color=STAR)


def antenna(c, x0, y0, path, step, busy):
    """The square of pigments with the walk on it."""
    def at(p):
        return (x0 + step * p[0], y0 + step * p[1])

    for i in range(SIDE):
        for j in range(SIDE):
            if (i, j) != TRAP:
                c.circle(at((i, j)), 0.17, color="#2F6B2A", fill=tint(PIGMENT, 0.5), width=0.8)
    x, y = at(TRAP)
    colour = GREY if busy else DONE
    c.rounded_rect(x - 0.29, y - 0.29, x + 0.29, y + 0.29, 0.08, color=colour, fill=tint(colour, 0.55), width=1.6)
    n = len(path) - 1
    for k in range(n):
        c.segment(at(path[k]), at(path[k + 1]), color=STAR, width=1.7)
    star(c, *at(path[0]), 0.2)
    return at


@figure("p9-14-antenna-to-trap", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two squares of 7 by 7 green pigments with a trap in the middle. An orange path begins at the same pigment in both. On the left the trap is open, and the path ends there after 13 jumps: an electron moves. On the right the trap is busy. The path goes past it, wanders on, and after 22 jumps the energy leaves as heat.")
def trap(c):
    """P9, Chapter 14, fig:gma-antenna. The seed is 2688, and it was chosen for a short walk. The same walk in both, and on the right it does not end at the trap."""
    page(c, FULL, 2.9)
    a, b = walk(2688, 200, True), walk(2688, 22, False)
    assert len(a) - 1 == 13 and b[: len(a)] == a and b.count(TRAP) == 2 and len(b) - 1 == 22
    step = 0.78
    for x0, path, busy, title in ((0.75, a, False, "the trap is open"), (7.75, b, True, "the trap is busy")):
        at = antenna(c, x0, 1.35, path, step, busy)
        words(c, x0 + 3 * step, 6.75, bold(title), color=GREY if busy else DONE)
        photon(c, (x0 - 0.6, 6.55), (at(path[0])[0] - 0.12, at(path[0])[1] + 0.2), 680, 2.0)
    x, y = 7.75 + step * b[-1][0], 1.35 + step * b[-1][1]
    c.circle((x, y), 0.21, color=STAR, fill=tint(STAR, 0.3), width=1.4)
    wavy(c, (x, y + 0.05), (13.2, 4.0), color=HEAT, width=1.9, turns=4)
    words(c, 13.0, 4.35, "heat", color=HEAT)
    words(c, 0.75 + 3 * step, 0.5, "13 jumps, then an electron moves")
    words(c, 7.75 + 3 * step, 0.5, "22 jumps, then heat")


@figure("p9-14-problem-one-lift-or-two", size=(0.95 * FULL, 3.0), aspect="auto", kind="drawing",
        alt="A ladder of potentials with low numbers above. Below are the hole at plus 1.25 and water at plus 0.82, above is NADPH at minus 0.32. One arrow goes up from the hole by 1.82 volts and ends at minus 0.57. A dashed line above it is marked: how high?")
def one(c):
    """P9, Chapter 14, fig:gma-problem-two."""
    page(c, 0.95 * FULL, 3.0)

    def y(v):
        return 0.7 + (1.45 - v) / 2.75 * 6.3

    c.arrow((1.25, 0.4), (1.25, 7.35), color=INK, width=0.9)
    for v in (1.0, 0.5, 0.0, -0.5, -1.0):
        c.segment((1.16, y(v)), (1.25, y(v)), color=INK, width=0.6)
        words(c, 1.05, y(v), f"{v:+.1f}".replace("-", "$-$").replace("+0.0", "0").replace("+", "$+$"), pos="left", size="footnotesize")
    words(c, 1.45, 7.35, "potential in V", pos="right", color=GREY)
    for v, a, b, name, hue in ((1.25, 4.3, 6.3, "hole, $+$1.25", INK), (0.82, 1.9, 3.7, "water, $+$0.82", INK), (-0.32, 10.2, 12.4, "NADPH, $-$0.32", DONE), (-0.57, 4.3, 6.3, "after one photon, $-$0.57", INK)):
        c.segment((a, y(v)), (b, y(v)), color=hue, width=2.6)
        x, side = (b + 0.15, "right") if v in (1.25, -0.57) else ((a + b) / 2, "center")
        words(c, x, y(v) + (0 if side == "right" else 0.35), name, pos=side, color=hue)
    way(c, (5.0, y(1.25) + 0.1), (5.0, y(-0.57) - 0.08), color=STAR, width=2.6)
    words(c, 5.2, y(0.2), "lift of 1.82 V", pos="right", color=STAR)
    words(c, 5.2, y(0.2) - 0.45, "one photon of 680 nm", pos="right", color=GREY)
    c.segment((4.3, y(-1.05)), (6.3, y(-1.05)), color=GREY, width=1.8, dash="dashed")
    words(c, 6.45, y(-1.05), "how high for the whole job?", pos="right", color=GREY)
    card(c, 8.6, 0.55, 12.6, 1.95, color=GREY)
    words(c, 10.6, 1.55, "0.43 V: hole to water")
    words(c, 10.6, 0.95, "0.70 V: the fall above")
