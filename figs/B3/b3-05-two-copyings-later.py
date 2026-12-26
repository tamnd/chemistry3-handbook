"""B3, Chapter 5, fig:dmg-two-copyings. Five invented pairs. The small red circle is the new oxygen."""

from _b3 import EDGE, RIGHT, page, tint
from _b3_05 import HOT, PAIR, comb, words
from chb.figlib import FULL, figure


@figure("b3-05-two-copyings-later", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Three duplexes of five pairs from top to bottom. In the first G, damaged and marked oG in red, stands opposite C. After the first copying it stands opposite a new A. After the second copying the A has a new T opposite, and the pair is T with A.")
def two_copyings_later(c):
    page(c, FULL, 3.5)
    rows = ((6.6, "TCOCA", "AGCGT", "damage", ("O6 and one more oxygen: oG", "The partner is still C.")),
            (3.65, "TCOCA", "AGAGT", "after the first copying", ("The new strand has A opposite oG.",)),
            (0.7, "TCTCA", "AGAGT", "after the second copying", ("The strand with A is the mould.", "T·A stands where G·C stood.")))
    x, pitch = 1.5, 0.78
    for j, (y, top, low, name, said) in enumerate(rows):
        c.rounded_rect(x + 2 * pitch - 0.36, y - 0.2, x + 2 * pitch + 0.36, y + PAIR + 0.2, 0.08, fill=tint(HOT, 0.85), color=None)
        xs = comb(c, x, y + PAIR, top.replace("O", "G"), up=False, pitch=pitch, width=0.54)
        comb(c, x, y, low, up=True, five="right", pitch=pitch, width=0.54)
        if "O" in top:
            c.circle((xs[2] + 0.36, y + PAIR - 0.32), 0.14, fill="white", color=HOT, width=1.5)
            words(c, xs[2] + 0.36, y + PAIR - 0.32, "o", colour=HOT)
        words(c, 6.6, y + 1.55, name, "right", HOT if j == 0 else "ink")
        for k, t in enumerate((said[1],) if j == 0 else said):
            words(c, 6.6, y + 1.05 - 0.45 * k, t, "right", "mutedtext")
        if j < 2:
            c.arrow((x + 2 * pitch, y - 0.35), (x + 2 * pitch, y - 0.95), color=EDGE, width=1.3)
    words(c, 11.9, 6.6 + 0.05, "can be mended", "center", RIGHT)
    words(c, 11.9, 3.65 + 0.05, "can still be seen", "center", RIGHT)
    words(c, 11.9, 0.7 + 0.05, "looks sound", "center", HOT)
