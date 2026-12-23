"""E1, Chapter 13, fig:cla-between-two-neighbours. Twelve names: what each can be at least and at most, when the fourth is
5 percent and the ninth is at most 1 percent. The moving figure has the same limits."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, WARN, note, quad

from chb.figlib import FULL, figure, tint

N, KNOWN, FIFTH, LINE = 12, 4, 5.0, 9


def limits(place):
    """The least and the most, in percent, for the name at this place."""
    if place == KNOWN:
        return FIFTH, FIFTH
    if place > KNOWN:
        return 0.0, 1.0 if place >= LINE else FIFTH
    most = (100 - FIFTH * (KNOWN - place)) / place           # the others before the known one are as large, those between it are 5
    after = FIFTH * (LINE - KNOWN - 1) + 1.0 * (N - LINE + 1)    # all that can stand after the known one
    return ((100 - FIFTH - after) / 3 if place == 1 else FIFTH), most


assert [round(v, 1) for v in limits(1)] == [23.7, 85.0] and [round(v, 1) for v in limits(3)] == [5.0, 31.7] and limits(2) == (5.0, 45.0)


@figure("e1-13-between-two-neighbours", size=(FULL, 2.9), kind="graph",
        alt="Twelve places from left to right, and over each a bar from the least to the most that the ingredient can be. Place 1: 23.7 to 85 "
            "percent. Place 2: 5 to 45. Place 3: 5 to 31.7. Place 4 is known, 5 percent. Places 5 to 8: from nearly 0 to 5. Places 9 to 12: "
            "at most 1 percent.")
def bars(c):
    page(c, FULL, 2.9)
    x0, y0, up, step = 1.35, 1.35, 0.06, 0.98
    for p in range(0, 101, 20):
        c.segment((x0, y0 + up * p), (x0 + step * N, y0 + up * p), color=tint(GREY, 0.65) if p else "ink", width=0.6 if p else 1.0)
        note(c, x0 - 0.12, y0 + up * p, rf"{p}\,\%", "left")
    for k in range(1, N + 1):
        low, high = limits(k)
        x = x0 + step * (k - 0.5)
        colour = FRONT if k == KNOWN else WARN if k >= LINE else BACK_SIDE
        if k == KNOWN:
            c.segment((x - 0.36, y0 + up * low), (x + 0.36, y0 + up * low), color=colour, width=3.0)
        else:
            quad(c, x - 0.3, y0 + up * low, x + 0.3, y0 + up * high, color=colour, width=1.0, fill=tint(colour, 0.6))
        note(c, x, y0 - 0.3, str(k), "center")
        note(c, x, y0 + up * high + 0.26, f"{high:.1f}" if k == 3 else f"{high:g}", "center", colour)
    note(c, x0 + step * 0.5, y0 + up * limits(1)[0] + 0.25, "23.7", "center", BACK_SIDE)
    note(c, x0 + step * 3.5, 0.5, "urea, known", "center", FRONT)
    note(c, x0 + step * 8.5, 0.5, "the preservative", "center", WARN)
    note(c, x0 + step * 0.5, 0.5, "first", "center", "mutedtext")
    note(c, x0 + step * 6.4, 5.2, ("top of a bar: the most that it can be", "foot of a bar: the least"), "right", "mutedtext")
