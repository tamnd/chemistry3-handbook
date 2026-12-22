"""F2, Chapter 12, fig:nbk-plan-left. The plan on the left side, and what was done on the right side."""

from _f2_12 import INK, hand, page, said

from chb.figlib import FULL, figure

HIGH = 3.9
ROWS = [("clips out with a magnet", "the same", False), ("50 mL of cold water", "50 mL, 40 °C: the tap ran warm", True), ("one coffee filter", "two: the first one leaked", True),
        ("one rinse", "two rinses, 15 mL each", True), ("dry on the next day", "dry on the third day", True)]


@figure("f2-12-plan-left-done-right", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="An open book. Left page, the plan, written before; right page, what was done. " + " ".join(f"{a}: {b}." for a, b, _ in ROWS))
def plan_left(c):
    c.view(0, 13.46, 0, HIGH)
    left = page(c, 0.1, 0.1, 6.6, HIGH - 0.05, step=0.55, first=0.4)
    right = page(c, 6.6, 0.1, 13.3, HIGH - 0.05, step=0.55, first=0.4)
    c.text((0.4, left(0)), r"\strut\textbf{Plan}, written before", pos="right", gap=0, size="footnotesize")
    c.text((7.0, right(0)), r"\strut\textbf{Done}, written while it happened", pos="right", gap=0, size="footnotesize")
    for i, (a, b, other) in enumerate(ROWS):
        y = left(i + 1.1)
        hand(c, 0.4, y, a)
        hand(c, 7.0, y, b, color="#B3471B" if other else INK)
        c.arrow((5.2, y), (6.85, y), color="#B3471B" if other else "muted", width=0.9)
