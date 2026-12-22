"""F3, Chapter 1, fig:val-count-of-pieces. One stack beside two rows of equal pieces: millimetres, and sixteenths of an inch."""

from _f3_01 import LATER, READ, STACKS, tint

from chb.figlib import FULL, figure

THICK = STACKS[0][2]
SIXTEENTH = 25.4 / 16                                  # mm; the inch is 25.4 mm exactly
COUNT = THICK / SIXTEENTH
assert abs(SIXTEENTH - 1.5875) < 1e-12 and f"{COUNT:.2f}" == "7.81" and f"{COUNT:.1f}" == "7.8"


@figure("f3-01-count-of-pieces", size=(FULL, 2.0), kind="drawing",
        alt="A bar for the stack. Under it a row of twelve whole small blocks and a part of a thirteenth, with the count 12.4. Above "
            "it a row of seven whole larger blocks and most of an eighth, with the count 7.8.")
def count_of_pieces(c):
    def row(y, piece, count, colour, words):
        n = int(count) + 1
        for k in range(n):
            a, b = k * piece, (k + 1) * piece
            c.polygon([(a, y), (b, y), (b, y + 0.9), (a, y + 0.9)], color="muted", width=0.6, fill="white")
            e = min(b, THICK)
            c.polygon([(a, y), (e, y), (e, y + 0.9), (a, y + 0.9)], color=colour, width=0.8, fill=tint(colour, 0.7))
            if b <= THICK:                             # the last piece is not whole, so it has no number
                c.label(((a + b) / 2, y + 0.45), str(k + 1), pos="center", size="footnotesize")
        c.text((14.0, y + 0.45), words, pos="right", gap=0, color=colour)

    row(2.9, SIXTEENTH, COUNT, LATER, "7.8 pieces")
    row(0.0, 1.0, THICK, READ, "12.4 pieces")
    c.polygon([(0, 1.4), (THICK, 1.4), (THICK, 2.4), (0, 2.4)], width=1.0, fill=tint("muted", 0.75))
    c.text((THICK / 2, 1.9), "the stack", pos="center")
    c.text((0, 4.3), "sixteenths of an inch", pos="right", gap=0, color=LATER)
    c.text((0, -0.55), "millimetres", pos="right", gap=0, color=READ)
    for x in (0, THICK):
        c.segment((x, -0.15), (x, 3.95), color="ink", width=0.7, dash="dashed")
