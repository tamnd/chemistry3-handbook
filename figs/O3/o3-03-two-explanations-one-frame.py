"""O3, Chapter 3: two explanations one frame."""

from _o3_03 import squares
from _o3_03_draw import FULL, page, GREY, LOAN, PUSH, tint, words, figure


@figure("o3-03-two-explanations-one-frame", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Two rows of bars, with the gap form as 100. Above, full clouds with full clouds: 100 in the gap form and 109 on "
            "top. Below, full clouds with empty places: 100 in the gap form and 85 on top.")
def two_explanations_one_frame(c):
    page(c, FULL, 2.35)
    for row, (y, column, name, more, ink) in enumerate(((3.55, "full_with_full", "full with full", "more on top: push", PUSH), (0.65, "full_with_empty", "full with empty", "less on top: loan", LOAN))):
        words(c, 0.2, y + 1.35, name, ink, pos="right")
        words(c, 0.2, y + 0.85, more, "mutedtext", pos="right")
        gap = squares(60, column)
        for k, (turn, form) in enumerate(((60, "gap form"), (0, "on top"))):
            v = 100 * squares(turn, column) / gap
            z = y + 1.25 - 0.95 * k
            words(c, 5.35, z + 0.33, form, pos="left")
            c.polygon([(5.6, z), (5.6 + 0.062 * v, z), (5.6 + 0.062 * v, z + 0.66), (5.6, z + 0.66)], fill=tint(ink, 0.45 if k else 0.72), color=ink, width=0.9)
            words(c, 5.75 + 0.062 * v, z + 0.33, f"{v:.0f}", ink, pos="right")
    c.segment((5.6, 0.35), (5.6, 5.75), color="ink", width=0.7)
    c.segment((0.2, 3.08), (13.3, 3.08), color=GREY, width=0.5)
