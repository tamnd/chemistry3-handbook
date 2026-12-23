"""A1, Chapter 10, fig:bee-opening. Strong and thin tea in two equal glasses, from the side and from above."""

from _a1_10 import EDGE, STRUT, TEA, W, above, glass, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"
MM, FLOOR, WIDE = 0.05, 1.45, 56                 # centimetres on paper for a millimetre, the table, the width of a glass in millimetres
STRONG, THIN = (30, 1.0), (48, 0.625)
assert abs(STRONG[0] * STRONG[1] - THIN[0] * THIN[1]) < 1e-9


@figure("a1-10-opening-two-glasses", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Left, from the side: a glass with dark tea 30 mm high and an equal glass with paler tea 48 mm high. Right, from above: two circles with exactly one "
            "and the same brown colour.")
def opening(c):
    page(c, FULL, 2.55)
    c.polygon([(0, 0.95), (7.5, 0.95), (7.5, FLOOR - 0.12), (0, FLOOR - 0.12)], fill="#F8F6F0", color="#CFC8B8", width=0.6)
    for x, (mm, share), words in ((1.95, STRONG, "strong tea"), (5.45, THIN, "thin tea")):
        glass(c, x, FLOOR, WIDE * MM, 75 * MM, mm * MM, seen(TEA, WIDE, share))
        x1 = x + WIDE * MM / 2 + 0.22
        c.segment((x1 - 0.08, FLOOR), (x1 + 0.08, FLOOR), color=EDGE, width=0.8)
        c.segment((x1 - 0.08, FLOOR + mm * MM), (x1 + 0.08, FLOOR + mm * MM), color=EDGE, width=0.8)
        c.segment((x1, FLOOR), (x1, FLOOR + mm * MM), color=EDGE, width=0.8)
        c.text((x, FLOOR + 75 * MM - 0.42), STRUT + f"{mm} mm")
        c.text((x, 0.5), STRUT + words)
    c.rounded_rect(8.15, 1.0, 13.36, 5.2, 0.12, fill="#FCFBF7", color="#CFC8B8", width=0.8)
    for x, (mm, share) in ((9.45, STRONG), (12.06, THIN)):
        above(c, x, 3.1, 1.05, seen(TEA, 2 * mm, share))
    c.text((3.7, 5.95), STRUT + "from the side", color="mutedtext")
    c.text((10.75, 5.95), STRUT + "from above", color="mutedtext")
    c.text((10.75, 0.5), STRUT + "one colour")
