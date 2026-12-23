"""Q1, Chapter 13, fig:scf-summary. The circle, the card, the result, and what the method never finds."""
from _q1_13 import FULL, GAIN, GREY, KINETIC, ONE, SQUARE, TOTAL, TWO, bar, box, card, lines, page, rows

from chb.figlib import figure


@figure("q1-13-summary-method", size=(FULL, 3.4), kind="drawing",
        alt="Left a card of integrals: S, H and the pushes. An arrow leads from it into a circle of four boxes: guess, build the push, solve, compare. From compare an arrow leads back to build, and another one to the result: orbitals, levels, energy. "
            "Under them a scale of energies for HeH plus: from minus 2.861 with the card to minus 2.933 with a large set, a step that more functions give; then to minus 2.977, a dashed step that the average cloud never finds.")
def one_page(c):
    page(c, FULL, 3.4)
    card(c, 0.1, 4.1, 2.9, 7.6, color="ink", fill="#FDF3E9", width=1.0)
    c.text((1.5, 8.05), "bell curves")
    for i, s in enumerate(("S", r"H_{\mu\nu}", r"(\mu\nu\vert\lambda\sigma)")):
        c.label((1.5, 7.0 - 1.1 * i), s, pos="center")
    boxes = {"guess": (3.9, 6.6, GREY, "guess a cloud"), "build": (3.9, 4.1, KINETIC, "build the push"), "solve": (7.1, 4.1, ONE, "solve for one"), "compare": (7.1, 6.6, SQUARE, "compare")}
    for x, y, colour, words in boxes.values():
        box(c, x, y, x + 2.5, y + 1.0, words, color=colour)
    for path in ([(2.95, 4.6), (3.85, 4.6)], [(5.15, 6.55), (5.15, 5.15)], [(6.45, 4.6), (7.05, 4.6)], [(8.35, 5.15), (8.35, 6.55)], [(7.05, 6.8), (6.0, 5.15)], [(9.65, 7.1), (10.45, 7.1)]):
        c.path(path, color=TOTAL, width=1.3, arrow="->")
    c.text((6.75, 5.85), "not yet", pos="right", color="muted")
    box(c, 10.5, 4.1, 13.36, 7.6, "", color=GAIN)
    lines(c, 11.93, 6.95, "orbitals", "levels", "energy", "form of the", "molecule", step=0.55)
    c.text((11.93, 8.05), "at rest", color=GAIN)
    # the scale of energies
    large = next(r for r in rows("sets.csv") if r["molecule"] == "HeH+" and r["functions"] == "60")
    e = (-2.8607, float(large["one_determinant_hartree"]), float(large["all_arrangements_hartree"]))
    assert [round(v, 3) for v in (e[0] - e[1], e[1] - e[2])] == [0.072, 0.045] or round(e[0] - e[2], 3) == 0.117
    x = [0.9 + (e[0] - v) / (e[0] - e[2]) * 11.6 for v in e]
    bar(c, x[0], 1.6, x[1], 2.3, TWO, k=0.7)
    bar(c, x[1], 1.6, x[2], 2.3, SQUARE, k=0.9, dash="dashed")
    c.text(((x[0] + x[1]) / 2, 1.95), "0.072, more functions find it")
    c.text(((x[1] + x[2]) / 2, 1.95), "0.045, never found", color=SQUARE)
    for p, v in zip(x, e, strict=True):
        c.segment((p, 1.6), (p, 1.35), color=TOTAL, width=0.9)
        c.label((p, 1.05), f"{{-}}{-v:.3f}", pos="center")
    c.text((0.1, 2.8), r"energy of $\mathrm{HeH}^+$ at 1.4632 bohr, in $E_\mathrm{h}$", pos="right", gap=0, color="muted")
    lines(c, x[0], 0.5, "this card", color="muted")
    lines(c, x[1], 0.5, "large set", color="muted")
    lines(c, x[2] - 0.3, 0.5, "all arrangements", color="muted")
