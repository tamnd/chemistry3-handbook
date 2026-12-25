"""O3, Chapter 2: take one hydrogen."""

from _o3_02_draw import FULL, page, IN, level, rise, SMALL_RING, words, figure


@figure("o3-02-take-one-hydrogen", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Levels for 2-methylpropane, written RH. A dotted line at zero stands for the elements. The molecule lies 134.2 "
            "below it. The radical and a hydrogen atom lie 48.0 plus 218.0, or 266.0, above it. The height between the two "
            "levels is the bond dissociation energy, 400.2 kilojoules per mole.")
def take_one_hydrogen(c):
    page(c, FULL, 2.7)
    y = lambda e: 2.0 + 0.0115 * (e + 134.2)
    c.segment((0.6, y(0)), (12.9, y(0)), color="mutedtext", width=0.7, dash="dotted")
    words(c, 12.9, y(0) + 0.25, "the elements, 0", "mutedtext", pos="left")
    level(c, 0.9, 4.6, y(-134.2), colour=SMALL_RING)
    words(c, 2.75, y(-134.2) - 0.35, "RH, here 2-methylpropane", SMALL_RING)
    level(c, 6.3, 10.0, y(266), colour=IN)
    words(c, 8.15, y(266) + 0.33, "R + H, two pieces", IN)
    c.segment((4.6, y(-134.2)), (6.3, y(-134.2)), color="muted", width=0.6, dash="dotted")
    rise(c, 5.6, y(-134.2), y(266), "D = 400.2", side="right")
    rise(c, 1.6, y(0), y(-134.2), "$-$134.2", "mutedtext", both=False)
    c.segment((8.2, y(48)), (9.5, y(48)), color=IN, width=1.0)
    rise(c, 8.85, y(0), y(48), "48.0 for R", "mutedtext", both=False)
    rise(c, 8.85, y(48), y(266), "218.0 for H", "mutedtext", both=False)
    words(c, 6.7, 0.75, "All numbers in kJ/mol. The height D is the bond dissociation energy.")
