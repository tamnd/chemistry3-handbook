"""Q2, Chapter 12, fig:err-four-winners. Five functionals of one paper, ranked by four numbers."""
from _q2_12 import FULL, GOOD, INK, STRUT, figure, lines, np, page, tint


@figure("q2-12-one-list-four-winners", size=(FULL, 2.75), kind="graph",
        alt="Four columns: size of the mean error, mean absolute error, spread, and range from the lowest to the highest error. In each column five names stand in the order of the number. The first places are PBE0, CAM-B3LYP, LC-omega-PBE and B97-1. No name is first twice.")
def chart(c):
    page(c, FULL, 2.75)
    # kcal/mol: mean absolute error, mean error, spread, lowest, highest error (Pernot and Savin 2018)
    t = {"B3LYP": (7.8, 7.2, 7.9, -7.8, 39.5), "B97-1": (6.1, 4.8, 6.8, -9.3, 24.7), "CAM-B3LYP": (4.2, 2.3, 6.6, -7.8, 32.7),
         "LC-ωPBE": (5.1, 2.9, 6.4, -14.0, 27.3), "PBE0": (5.5, -1.0, 8.2, -31.1, 29.3)}
    how = (("size of the ME", lambda v: abs(v[1])), ("MAE", lambda v: v[0]), ("spread", lambda v: v[2]), ("lowest to highest", lambda v: v[4] - v[3]))
    first = [min(t, key=lambda n: g(t[n])) for _, g in how]
    assert first == ["PBE0", "CAM-B3LYP", "LC-ωPBE", "B97-1"]
    for j, (head, g) in enumerate(how):
        x = 1.0 + 3.13 * j
        lines(c, x + 1.45, 6.6, head)
        for i, n in enumerate(sorted(t, key=lambda n: g(t[n]))):
            y = 5.75 - 1.0 * i
            win = i == 0
            c.rounded_rect(x, y - 0.38, x + 2.9, y + 0.38, 0.1, color=GOOD if win else "light", fill=tint(GOOD, 0.8) if win else "white", width=1.6 if win else 0.8)
            c.text((x + 0.15, y), STRUT + n, pos="right", gap=0, color=INK if win else "muted")
            c.text((x + 2.75, y), STRUT + f"{4.184 * g(t[n]):.0f}", pos="left", gap=0, color=INK if win else "muted")
    for i in range(5):
        c.text((0.45, 5.75 - i), STRUT + f"{i + 1}.", gap=0, color="muted")
    lines(c, 7.1, 0.7, "all numbers in kJ/mol, the best on top", color="muted", size="footnotesize")
