"""O2, Chapter 3, fig:imi-slow-step. Two passes in a row at pH 1 and at pH 7."""
# the model: the second pass minus the first is RT ln 10 (pH - 3) = 5.708 kJ/mol for each unit. The two valleys and the first pass at pH 7 are free

from _o2_03 import FULL, IN, MOVES, OUT, RT, card, figure, lines, math, move, np, page, words

H = 2.7
PER = 0.052                                             # cm for 1 kJ/mol
assert MOVES


@figure("o2-03-slow-step-changes", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two energy curves, each with two passes and a valley between them. Left, pH 1: the first pass, the attack, is the higher one, by 11 "
            "kilojoules per mole, and the start lies deep, because the amine has a proton. Right, pH 7: the second pass, the loss of water, is the "
            "higher one, by 23 kilojoules per mole. The highest pass of each curve has a dot.")
def slow_step(c):
    page(c, FULL, H)
    for x0, ph, base, first in ((0.1, 1, 1.0, 5.0), (6.85, 7, 2.1, 4.1)):
        card(c, x0, 0.1, x0 + 6.5, 6.75)
        words(c, x0 + 0.3, 6.4, f"pH {ph}", pos="right")
        second = first + PER * RT * math.log(10) * (ph - 3)
        stops = [(0.4, base), (1.0, base), (2.2, first), (3.3, 2.9), (4.4, second), (5.5, 1.7), (6.1, 1.7)]
        pts = []
        for (xa, ya), (xb, yb) in zip(stops, stops[1:], strict=False):
            t = np.linspace(0, 1, 26)
            pts += [(x0 + xa + (xb - xa) * s, ya + (yb - ya) * (1 - math.cos(math.pi * s)) / 2) for s in t]
        c.path(pts, color="ink", width=1.4)
        high = (2.2, first) if first > second else (4.4, second)
        c.circle((x0 + high[0], high[1]), 0.1, color="ink", fill="ink")
        words(c, x0 + high[0], high[1] + 0.38, "the slow step")
        move(c, "A", x0 + 2.2, first - 0.5)
        move(c, "L", x0 + 4.4, second - 0.5)
        lo, hi, far = (second, first, 5.35) if ph == 1 else (first, second, 1.2)
        c.segment((x0 + high[0] + (0.2 if ph == 1 else -0.2), hi), (x0 + far, hi), color="muted", width=0.6, dash="dashed")
        c.segment((x0 + (4.6 if ph == 1 else 2.0), lo), (x0 + far, lo), color="muted", width=0.6, dash="dashed")
        x = x0 + far + (-0.1 if ph == 1 else 0.1)
        c.segment((x, lo), (x, hi), color="muted", width=1.0)
        words(c, x + (0.15 if ph == 1 else -0.15), (lo + hi) / 2, f"{round(abs(second - first) / PER)}", "ink", "right" if ph == 1 else "left")
        words(c, x0 + 0.35, base - 0.4, "amine with its proton" if ph == 1 else "free amine", IN if ph == 7 else OUT, "right")
        words(c, x0 + 6.2, 1.3, "imine", pos="left")
        words(c, x0 + 3.3, 2.5, "OH and N")
    lines(c, 13.2, 6.35, ("in kJ/mol",), "muted", "left")
