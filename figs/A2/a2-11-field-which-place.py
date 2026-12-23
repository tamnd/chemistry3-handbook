"""A2, Chapter 11, fig:noe-field. The strip with the eleventh question; the pieces are known, their places are not."""

from _a2_11 import FULL, PROTON, WIDE, figure, frames, math, page, plain, strip, words


@figure("a2-11-field-which-place", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="On top the strip of the fourteen questions, with which place in colour. Below two frames. Left, what we know: a ring of "
            "benzene and beside it the three groups OH, CH3 and CH(CH3)2. Right, what we ask: the same ring with six empty circles "
            "round it, and in each a question mark.")
def field(c):
    page(c, FULL, 3.3)
    strip(c, 0, WIDE, 8.34, 11)
    (a, x0, x1), (b, _, _) = frames(c, ("", ""), 5.85)
    words(c, a, 0.5, "the pieces")
    words(c, b, 0.5, "the question: which place?")
    plain(c, "benzene", x0 + 1.9, 3.35, 0.95)
    for y, group in ((4.75, "OH"), (3.35, r"CH$_3$"), (1.95, r"CH(CH$_3$)$_2$")):
        c.rounded_rect(x1 - 2.75, y - 0.42, x1 - 0.45, y + 0.42, 0.1, color=PROTON, width=1.2, fill="white")
        words(c, x1 - 1.6, y, group)
    d = plain(c, "benzene", b, 3.35, 0.95)
    for p in d.at:
        k = math.atan2(p[1] - 3.35, p[0] - b)
        q = (b + 1.85 * math.cos(k), 3.35 + 1.85 * math.sin(k))
        c.segment((b + 1.0 * math.cos(k), 3.35 + 1.0 * math.sin(k)), (b + 1.53 * math.cos(k), 3.35 + 1.53 * math.sin(k)), color="ink", width=1.0)
        c.circle(q, 0.3, n=40, color=PROTON, fill="white", width=1.6)
        words(c, *q, "?", colour=PROTON)
