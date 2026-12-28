"""Q2, Chapter 1, fig:pln-opening. One line of output on a screen and seven empty boxes around it."""
from _q2_01 import FULL, HYBRID, STRUT, WATER, card, figure, lines, page, tint


@figure("q2-01-opening-one-line-of-output", size=(FULL, 3.0), kind="drawing",
        alt="In the middle a dark screen with one line of output: water, minus 76.02677. Around it stand seven empty boxes. "
            "Their names are: which molecule, which shape, which method, which functions, which unit, which temperature, and, in a thicker frame, what for.")
def opening(c):
    page(c, FULL, 3.0)
    c.rounded_rect(4.25, 2.95, 9.2, 4.75, 0.15, color="ink", fill="#111827", width=1.4)
    c.text((6.72, 3.85), STRUT + r"\texttt{water \ −76.02677}", color="white")
    assert round(WATER["cc-pvdz"], 5) == -76.02677
    boxes = (("which molecule?", 0.2, 5.55), ("which shape?", 4.95, 5.55), ("which method?", 9.7, 5.55), ("which functions?", 0.2, 3.25), ("which unit?", 9.7, 3.25),
             ("which temperature?", 0.2, 0.75), ("what for?", 9.7, 0.75))
    for name, x, y in boxes:
        last = name == "what for?"
        card(c, x, y, x + 3.55, y + 0.95, color=HYBRID if last else "muted", fill=tint(HYBRID, 0.92) if last else "white", width=1.8 if last else 0.9)
        lines(c, x + 1.78, y + 1.25, name, color=HYBRID if last else "ink")
    for p, q in (((3.75, 5.6), (4.7, 4.85)), ((6.72, 5.5), (6.72, 4.85)), ((9.7, 5.6), (8.75, 4.85)), ((3.8, 3.75), (4.2, 3.8)), ((9.65, 3.75), (9.25, 3.8)),
                 ((3.75, 1.65), (4.7, 2.85)), ((9.7, 1.65), (8.75, 2.85))):
        c.segment(p, q, color="light", width=0.9)
    lines(c, 6.72, 1.45, "Is that good?", color="muted")
