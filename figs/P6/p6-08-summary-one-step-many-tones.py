"""P6, Chapter 8, fig:qui-summary. The chapter in four pictures."""

from _p6_08 import ENERGY, FACTOR, FULL, GREY, SMALL, THREE_R, WAY, all_tones, arrow, card, one_step, page, rungs, words

from chb.figlib import figure


@figure("p6-08-summary-one-step-many-tones", size=(FULL, 2.4), kind="map",
        alt="Four cards with arrows. All shakes awake: a flat line, 24.9 joules per kelvin and mole. One step for all: a curve that starts "
        "late, diamond with 1300 kelvin. All tones: a curve that starts with the third power, copper in the cold. Half a step at 0 "
        "kelvin: a valley with one level above its bottom.")
def f(c):
    page(c, FULL, 2.4)
    assert f"{THREE_R:.1f}" == "24.9"
    rows = (
        ("all shakes awake", "$3R$ = 24.9", "J/(K mol)", GREY),
        ("one step for all", "1300 K", "for diamond", FACTOR),
        ("all tones", "$T^3$ in the cold", "for all crystals", WAY),
        ("half a step stays", "$\\frac12h\\nu$", "at 0 K", ENERGY),
    )
    for i, (a, b, d, color) in enumerate(rows):
        x = 0.2 + 3.35 * i
        card(c, x, 0.4, x + 2.95, 5.7, [], color=color, k=0.94)
        words(c, x + 1.47, 5.3, a)
        words(c, x + 1.47, 1.5, b, color="ink" if color == GREY else color)
        words(c, x + 1.47, 0.9, d, size=SMALL, color=GREY)
        if i < 3:
            arrow(c, (x + 2.98, 3.1), (x + 3.32, 3.1), width=1.5)
            u, v = x + 0.35, 2.2
            c.path([(u, v + 2.6), (u, v), (u + 2.35, v)], width=0.9)
            c.segment((u, v + 2.2), (u + 2.3, v + 2.2), color=GREY, width=1.8 if i == 0 else 0.8, dash=None if i == 0 else "dashed")
        if i in (1, 2):
            model = one_step if i == 1 else all_tones
            c.path([(u + 2.3 * j / 60, v + 2.2 * model(1.1 * j / 60)) for j in range(1, 61)], color=color, width=2.0)
    m, v = 0.2 + 3.35 * 3 + 1.47, 2.25
    c.path([(m + 1.1 * j / 30, v + 2.4 * (j / 30) ** 2) for j in range(-30, 31)], width=1.5)
    rungs(c, m - 0.45, m + 0.45, v, 0.42, [1], color=ENERGY, width=2.2)
