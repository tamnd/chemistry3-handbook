"""Q2, Chapter 5, fig:sad-check-shapes. For the check: four shapes of an invented ring of seven atoms."""
from _q2_05 import BAD, FULL, STRUT, card, figure, num, page

SHAPES = (("P", (110, 190, 240), 0), ("Q", (-85, 140, 210), 6), ("R", (60, 150, 230), 3), ("S", (-160, -40, 180), 35))


@figure("q2-05-check-order-the-shapes", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="Four cards for the shapes P, Q, R and S. P has the waves 110, 190 and 240 and the height 0. Q has minus 85, 140 and 210 and the height 6. R has 60, 150 and 230 and the height 3. S has minus 160, minus 40 and 180 and the height 35.")
def chart(c):
    page(c, FULL, 1.7)
    assert [sum(v < 0 for v in w) for _, w, _ in SHAPES] == [0, 1, 0, 2]
    for i, (name, w, e) in enumerate(SHAPES):
        x = 0.25 + 3.28 * i
        card(c, x, 0.25, x + 3.05, 4.15)
        c.text((x + 0.35, 3.65), STRUT + rf"\textbf{{{name}}}", pos="right", gap=0)
        c.text((x + 2.8, 3.65), STRUT + f"{e} kJ/mol", pos="left", gap=0, color="muted")
        for j, v in enumerate(w):
            c.text((x + 1.95, 2.85 - 0.6 * j), STRUT + num(v, 0), pos="left", gap=0, color=BAD if v < 0 else "ink")
        c.text((x + 1.5, 0.65), STRUT + "lowest waves, cm⁻¹", size="footnotesize", color="muted")
