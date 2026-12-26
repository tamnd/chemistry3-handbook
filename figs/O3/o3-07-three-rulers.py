"""O3, Chapter 7, fig:ham-three-rulers. Eight para guests on the three rulers for no conversation, a plus and a minus in the row."""

from _o3_07 import FULL, MINUS, PLUS, POINT, PULL, PUSH, figure, formula, num, page, say, sigma

EIGHT_PARA = ("NH2", "OCH3", "CH3", "F", "Cl", "Br", "CN", "NO2")


@figure("o3-07-three-rulers", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three scales over each other, each from minus 1.4 to 1.3. The upper one is sigma plus, the middle one sigma, the lower one sigma "
            "minus. Thin lines join the places of one para guest. From sigma to sigma plus NH2 moves from minus 0.66 to minus 1.3 and OCH3 "
            "from minus 0.27 to minus 0.78. From sigma to sigma minus CN moves from 0.62 to 0.88 and NO2 from 0.78 to 1.23. The others "
            "move little.")
def three_rulers(c):
    page(c, FULL, 2.9)
    x0, x1 = 1.5, 12.9
    at = lambda v: x0 + (x1 - x0) * (v + 1.4) / 2.75
    high = {"plus": 5.7, "no": 3.6, "minus": 1.5}
    for kind, words, colour in (("plus", r"$\sigma^+$", PULL), ("no", r"$\sigma$", POINT), ("minus", r"$\sigma^-$", PUSH)):
        y = high[kind]
        c.segment((x0, y), (x1, y), color="ink", width=1.2)
        for k in range(-14, 14):
            c.segment((at(k / 10), y - (0.12 if k % 5 == 0 else 0.06)), (at(k / 10), y + (0.12 if k % 5 == 0 else 0.06)), color="ink", width=0.7)
        say(c, 0.75, y, words, colour)
    for v in (-1, -0.5, 0, 0.5, 1):
        say(c, at(v), 0.75, num(v), "mutedtext")
    spread = {"NH2": 0, "OCH3": 0, "CH3": -0.03, "F": -0.02, "Cl": 0.0, "Br": 0.13, "CN": -0.02, "NO2": 0.04}
    for g in EIGHT_PARA:
        a, b = sigma("p", g), PLUS[g][1]
        colour = PUSH if a < 0 else PULL
        c.segment((at(b), high["plus"]), (at(a), high["no"]), color=colour, width=0.7)
        c.circle((at(a), high["no"]), 0.085, fill=colour, color=colour, width=0.6)
        c.circle((at(b), high["plus"]), 0.085, fill=colour, color=colour, width=0.6)
        say(c, at(b + spread[g]), high["plus"] + 0.42, formula(g))
        if g in MINUS:
            c.segment((at(a), high["no"]), (at(MINUS[g]), high["minus"]), color=colour, width=0.7)
            c.circle((at(MINUS[g]), high["minus"]), 0.085, fill=colour, color=colour, width=0.6)
            say(c, at(MINUS[g]), high["minus"] - 0.42, formula(g))
    say(c, x1, high["plus"] + 0.95, "a plus in the row", PULL, "left")
    say(c, x0, high["minus"] + 0.45, "a minus in the row", PUSH, "right")
