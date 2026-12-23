"""A1, Chapter 9, fig:grv-balance-counter. Two weighings of 1905: silver goes in, silver chloride comes out."""

from _a1_09 import ANALYTE, STRUT, TITRANT, W, balance, ball, go, heap, lines, page

from chb.figlib import FULL, figure

H = 2.6
AG_MASS, AGCL_MASS = 7.24427, 9.62508
assert round(AGCL_MASS - AG_MASS, 5) == 2.38081


@figure("a1-09-balance-as-counter", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two balances with an arrow between them. On the left one lies a piece of silver, 7.24427 grams, and below it stand six silver atoms. On the right one lies a white solid, 9.62508 grams, and below it stand six "
            "pairs of one silver and one chlorine each. Over the arrow stands: each silver takes one chlorine, 2.38081 grams more.")
def counter(c):
    page(c, FULL, H)
    left, right, a = 2.2, W - 2.2, 0.5
    top = balance(c, left, 2.5, f"{AG_MASS} g")
    c.rounded_rect(left - 0.65, top, left + 0.65, top + 0.42, 0.1, fill="#CBD5E1", color="#64748B", width=1.1)
    top = balance(c, right, 2.5, f"{AGCL_MASS} g")
    heap(c, right, top, 1.9, 0.8)
    c.text((left, 6.1), STRUT + "\\textbf{pure silver}")
    c.text((right, 6.1), STRUT + "\\textbf{silver chloride}")
    n = [0, 0]
    for k in range(6):
        ball(c, left - 1.5 + 0.6 * k, 1.35, "Ag", a)
        ball(c, right - 1.75 + 0.7 * k, 1.35, "Ag", a)
        ball(c, right - 1.75 + 0.7 * k, 1.78, "Cl", a)
        n[0] += 1
        n[1] += 1
    assert n == [6, 6]
    c.text((left, 0.6), STRUT + "silver atoms, some of them", color=TITRANT)
    c.text((right, 0.6), STRUT + "one chlorine on each", color=ANALYTE)
    go(c, (4.6, 3.7), (W - 4.6, 3.7))
    lines(c, W / 2, 4.6, ("each silver takes", "one chlorine"))
    lines(c, W / 2, 2.9, (f"{AGCL_MASS - AG_MASS:.5f} g", "more"), color=ANALYTE)
