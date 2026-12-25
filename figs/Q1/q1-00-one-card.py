"""Q1, Preface, fig:q1-one-card. A molecule, the card of ten numbers that stands for it, and the energy after some rounds by hand.

The card and the rounds are those of Chapter 13 (data/Q1/integral-cards)."""

from math import cos, pi, sin

from _q1_13 import BACK, END, FULL, HEH, SQUARE, STRUT, R, card, dots, energy, num, page, tint

from chb.figlib import FILL, figure

H = 2.5
KEYS = (("S", "S"), ("H_{11}", "H11"), ("H_{12}", "H12"), ("H_{22}", "H22"),
        ("(11|11)", "11|11"), ("(22|22)", "22|22"), ("(11|22)", "11|22"), ("(12|12)", "12|12"), ("(11|12)", "11|12"), ("(22|12)", "22|12"))
TEN = [(name, HEH[key]) for name, key in KEYS]
assert len(TEN) == 10 and round(energy({k: round(v, 4) for k, v in HEH.items()}, END) + round(2 / R, 4), 4) == -2.8605


@figure("q1-00-one-card", size=(FULL, H), kind="drawing",
        alt="On the left two nuclei, a helium and a hydrogen, in a cloud of dots that is thick around the helium. An arrow goes to a card with ten numbers: S 0.4508; H eleven minus 2.6527; H twelve minus 1.3472; H twenty-two minus 1.7318; "
            "and six pushes: 1.3072, 0.7746, 0.6057, 0.1773, 0.4373 and 0.3118. From the card a ring of three words, clouds, push, new clouds, turns around the word round, and an arrow leads to the result, minus 2.8605 hartrees.")
def one(c):
    page(c, FULL, H)
    k, x0, y0 = 1.0, 1.15, 3.6
    for a, b in dots(520):
        if -1.1 < a < 2.3 and abs(b) < 1.7:
            c.circle((x0 + k * a, y0 + k * b), 0.02, color=None, fill=SQUARE, layer=FILL)
    for a, r, name in ((0, 0.2, "He"), (k * R, 0.16, "H")):
        c.circle((x0 + a, y0), r, color="white", fill="#111827", width=0.6)
        c.text((x0 + a, y0), name, color="white", size="tiny", tick=True)
    c.text((1.75, 5.95), STRUT + "a molecule", size="small", color="muted", gap=0)
    c.text((1.75, 1.05), STRUT + r"$\mathrm{HeH}^+$, two electrons", size="small", gap=0)
    c.path([(3.75, y0), (4.45, y0)], color="muted", width=1.1, arrow="->")
    # the card
    c.text((6.6, 5.95), STRUT + "ten numbers", size="small", color="muted", gap=0)
    card(c, 4.6, 0.6, 8.6, 5.6, color="ink", fill=tint("#D97706", 0.92))
    for i, (name, v) in enumerate(TEN):
        y = 5.27 - 0.475 * i
        c.label((5.5, y), name, pos="center", size="small")
        c.label((8.25, y), num(v), pos="left", size="small")
    c.path([(8.75, y0), (9.35, y0)], color="muted", width=1.1, arrow="->")
    # the rounds and the end
    c.text((11.35, 5.95), STRUT + "a pencil", size="small", color="muted", gap=0)
    m, r = (11.35, 3.75), 1.3
    for i, word in enumerate(("the cloud", "its push", "a new cloud")):
        t0 = pi / 2 - 2 * pi * i / 3
        c.path([(m[0] + r * cos(t0 - u), m[1] + 0.8 * r * sin(t0 - u)) for u in [0.72 + 0.62 * j / 20 for j in range(21)]], color=SQUARE, width=1.4, arrow="->")
        p = (m[0] + r * cos(t0) * 0.98, m[1] + 0.8 * r * sin(t0))
        c.rounded_rect(p[0] - 0.92, p[1] - 0.25, p[0] + 0.92, p[1] + 0.25, 0.1, color=SQUARE, fill="white", width=0.8)
        c.text(p, STRUT + word, size="small", gap=0)
    c.text((m[0], m[1] - 0.02), STRUT + "again", size="small", color=SQUARE, gap=0)
    c.path([(11.35, 2.35), (11.35, 1.75)], color="muted", width=1.1, arrow="->")
    c.rounded_rect(9.7, 0.6, 13.0, 1.6, 0.12, color=SQUARE, fill=tint(SQUARE, 0.92), width=1.0, layer=BACK)
    c.label((11.35, 1.1), r"E = {-}2.8605\,E_\mathrm{h}", pos="center")
