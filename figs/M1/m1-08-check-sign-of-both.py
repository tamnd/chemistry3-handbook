"""M1, Chapter 8, fig:cei-check-signs. Four pairs of signs; the last column is for the reader."""

from _m1_08 import COLD, FULL, HOT, W, figure, page, words

ROWS = [("-", "-"), ("-", "+"), ("+", "-"), ("+", "+")]


@figure("m1-08-check-sign-of-both", size=(FULL, 1.75), kind="drawing",
        alt="A table with four rows. Row 1: heat change negative, entropy change negative. Row 2: negative and positive. Row 3: positive and negative. Row 4: both positive. The last column, when does it go, is empty.")
def f(c):
    page(c, FULL, 1.75)
    xs, top, step = (0.9, 3.0, 5.6, 9.9), 3.9, 0.78
    for x, t in zip(xs, ("row", r"$\Delta H$", r"$\Delta S$", "when does it go?"), strict=True):
        words(c, x, top + 0.02, t, "mutedtext")
    c.segment((0.3, top - 0.4), (W - 0.3, top - 0.4), color="muted", width=0.9)
    for k, (h, s) in enumerate(ROWS):
        y = top - 0.82 - step * k
        words(c, xs[0], y, str(k + 1))
        for x, sign in ((xs[1], h), (xs[2], s)):
            words(c, x, y, f"${sign}$", COLD if sign == "-" else HOT)
        c.rounded_rect(7.3, y - 0.29, W - 0.5, y + 0.29, 0.08, color="muted", width=0.7, dash="dashed")
