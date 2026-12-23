"""Q1, Chapter 6, fig:spi-lab-count-sheet. The three boards of the lab with the numbers of the ways."""

from _q1_06 import BACK, FULL, INK, KINETIC, SQUARE, WALL, page, text, tint, turned

from chb.figlib import figure

H = 2.45
A = {(a, b): 4 * (a - 1) + b for a in range(1, 5) for b in range(1, 5)}
B = {p: i for i, p in enumerate(((a, b) for a in range(1, 5) for b in range(a, 5)), 1)}
C = {p: i for i, p in enumerate(((a, b) for a in range(1, 5) for b in range(a + 1, 5)), 1)}
MEAN = [sum(abs(a - b) for a, b in s) / len(s) for s in (A, B, C)]
assert [len(s) for s in (A, B, C)] == [16, 10, 6] and [round(m, 2) for m in MEAN] == [1.25, 1.00, 1.67]


@figure("q1-06-lab-count-sheet", size=(FULL, H), kind="drawing",
        alt="Three boards of four by four fields. Board A has a number in every field, 1 to 16. Board B has the numbers 1 to 10 on the diagonal and above it. Board C has the numbers 1 to 6 above the diagonal only.")
def boards(c):
    page(c, FULL, H)
    s, y = 0.86, 1.25
    for i, (name, ways) in enumerate((("rule A: 16 ways", A), ("rule B: 10 ways", B), ("rule C: 6 ways", C))):
        x = 1.05 + 4.35 * i
        for a in range(1, 5):
            for b in range(1, 5):
                px, py = x + (a - 1) * s, y + (b - 1) * s
                on = (a, b) in ways
                c.path([(px, py), (px + s, py), (px + s, py + s), (px, py + s)], closed=True, color=WALL, width=0.7,
                       fill=(tint(KINETIC, 0.85) if a == b else tint(SQUARE, 0.88)) if on else tint(WALL, 0.75), layer=BACK)
                if on:
                    text(c, px + s / 2, py + s / 2, str(ways[a, b]), INK, size="small")
            text(c, x + (a - 0.5) * s, y, str(a), INK, "below", gap=3)
            text(c, x, y + (a - 0.5) * s, str(a), INK, "left", gap=3)
        text(c, x + 2 * s, y + 4 * s, name, INK, "above", gap=5, size="small")
        text(c, x + 2 * s, y - 0.45, "first counter", INK, "below", gap=2)
    turned(c, 0.72, y + 2 * s, "second counter")
