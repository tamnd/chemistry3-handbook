"""Q2, Chapter 4, fig:min-summary. The chapter on one page: start, walk, stop, test, and the name of the end."""
from _q2_04 import BAD, FORCE, FULL, GOOD, HYBRID, STRUT, card, figure, lines, page


@figure("q2-04-summary-start-walk-test", size=(FULL, 3.0), kind="drawing",
        alt="Four cards in a row. Start: a shape that you choose. Walk: energy and slopes, then a step by the learned curvatures. Stop: slope, step and change of the energy below their marks. Test: all wavenumbers above zero. A green arrow leads down to the name, minimum of HF/def2-TZVP from this start. A red arrow leads from the test back to the start: one below zero, push along it.")
def drawing(c):
    page(c, FULL, 3.0)
    parts = (("Start", "ink", ("a shape that", "you choose")), ("Walk", HYBRID, ("energy and slopes,", "a step, and again")),
             ("Stop", FORCE, ("slope, step and", "change of energy", "below their marks")), ("Test", GOOD, ("all wavenumbers", "above zero?")))
    w, y0, y1 = 2.85, 2.95, 5.35
    for i, (name, color, words) in enumerate(parts):
        x = 0.15 + 3.43 * i
        card(c, x, y0, x + w, y1, color=color, width=1.2)
        lines(c, x + w / 2, y1 - 0.42, name, color=color)
        lines(c, x + w / 2, y1 - 1.0, *words)
        if i:
            c.arrow((x - 0.53, 4.15), (x - 0.05, 4.15), color="ink", width=1.6)
    a, b = 0.15 + w / 2, 0.15 + 3.43 * 3 + w / 2
    c.path([(b, y1 + 0.05), (b, 6.2), (a, 6.2), (a, y1 + 0.08)], color=BAD, width=1.6, arrow="->")
    c.text(((a + b) / 2, 6.62), STRUT + "one below zero: push along this swing and walk again", gap=0, color=BAD)
    c.path([(b, y0 - 0.05), (b, 1.55)], color=GOOD, width=1.6, arrow="->")
    c.text((b - 0.15, 2.25), STRUT + "yes", pos="left", gap=0, color=GOOD)
    card(c, 5.3, 0.35, 13.3, 1.5, color=GOOD, width=1.2)
    c.text((9.3, 0.92), STRUT + "a minimum of HF/def2-TZVP, reached from this start", gap=0)
    c.text((0.15, 0.92), STRUT + "Another start may give another one.", pos="right", gap=0, color="muted")
