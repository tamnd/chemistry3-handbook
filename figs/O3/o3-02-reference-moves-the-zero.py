"""O3, Chapter 2: reference moves the zero."""

from _o3_02 import CH2_STEP, RINGS
from _o3_02_draw import FULL, page, FREE, rise, SMALL_RING, words, figure


@figure("o3-02-reference-moves-the-zero", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three pairs of levels for cyclopropane. The upper level is 53.3 kilojoules per mole each time. The lower one is "
            "three times the heat of a free group. With minus 20.7 the strain is 115.4, with minus 20.5 it is 114.8, and with "
            "minus 20.9 it is 116.0. The heights of the lower levels are drawn with larger differences.")
def reference_moves_the_zero(c):
    page(c, FULL, 2.7)
    high, low = 5.45, 1.85
    for k, (s, t) in enumerate(((RINGS[6] / 6, "cyclohexane"), (CH2_STEP, "eight chains"), (-20.9, "four chains"))):
        x = 0.4 + 4.35 * k
        y = low + 2.0 * (3 * s - 3 * CH2_STEP) * 0.45
        c.segment((x, high), (x + 3.7, high), color=SMALL_RING, width=2.0)
        c.segment((x, y), (x + 3.7, y), color=FREE, width=2.0)
        rise(c, x + 0.9, y, high, f"strain {53.3 - 3 * s:.1f}")
        words(c, x + 1.85, high + 0.3, "ring, +53.3", SMALL_RING)
        words(c, x + 3.6, y + 0.27, f"3 × ($-${-s:.1f})", FREE, pos="left")
        words(c, x + 1.85, 0.75, "free group from", "mutedtext")
        words(c, x + 1.85, 0.3, t, "mutedtext")
    c.segment((0.2, low), (13.2, low), color="muted", width=0.6, dash="dotted")
    words(c, 13.2, 6.5, "kJ/mol; the steps between the lower levels are drawn about 30 times too large", "mutedtext", pos="left")
