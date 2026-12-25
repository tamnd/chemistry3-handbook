"""O3, Chapter 9, fig:cuh-crystal-of-the-wrong-one. What the crystal shows, what the flask gives, and three ways out."""

from _o3_09 import A_INK, B_INK, GREY, R, cross, flask, hook, page, say, tint
from _o3_ideas import box, link

from chb.figlib import FULL, figure


@figure("o3-09-crystal-of-the-wrong-one", size=(FULL, 2.7), kind="drawing",
        alt="On the left a crystal of complex X, which would give S. Under it a flask that gives mostly R. Arrows lead from both to a box: "
            "they do not fit. On the right three ways out: 1, the alkene comes after the hydrogen; 2, the crystal is an accident, ruled "
            "out by the spectrum of the liquid; 3, X is common but hardly reacts, and Y makes the product.")
def views(c):
    page(c, FULL, 2.7)
    x, y = 1.7, 5.0
    c.path([(x - 1.0, y - 0.45), (x + 0.55, y - 0.7), (x + 1.05, y + 0.05), (x + 0.6, y + 0.85), (x - 0.75, y + 0.9), (x - 1.25, y + 0.25)], closed=True, color=A_INK, width=1.3,
           fill=tint(A_INK, 0.85))
    c.path([(x - 1.25, y + 0.25), (x - 0.35, y + 0.2), (x + 1.05, y + 0.05)], color=A_INK, width=0.8)
    c.path([(x - 1.0, y - 0.45), (x - 0.35, y + 0.2), (x - 0.75, y + 0.9)], color=A_INK, width=0.8)
    say(c, x, 6.3, "crystal: complex X")
    say(c, x, 3.85, "X would give S", color=A_INK)
    flask(c, x, 1.0, 2.2, colour=B_INK)
    say(c, x, 0.5, "flask: mostly R", color=B_INK)
    from_x = box(c, 5.05, 3.5, 2.1, 1.1, ["This does", "not fit."])
    link(c, (x + 0.2, 4.6, 2.4, 0.8), from_x)
    link(c, (x + 0.2, 2.3, 1.8, 0.8), from_x)
    WAYS = ((5.75, "1", ("The hydrogen comes first,", "the alkene later."), "not for this helper", False),
            (3.55, "2", ("The crystal is an accident:", "the rare one crystallised."), "spectrum of the liquid", False),
            (1.35, "3", ("X is common and slow,", "Y is rare and fast."), "left", True))
    for yy, n, lines, end, stays in WAYS:
        b = box(c, 10.3, yy, 5.7, 1.75, [""], colour="#0F6868" if stays else GREY, strong=stays)
        link(c, from_x, b)
        say(c, 7.65, yy + 0.5, r"\textbf{" + n + "}", pos="right")
        for i, t in enumerate(lines):
            say(c, 8.05, yy + 0.5 - 0.42 * i, t, pos="right")
        (hook if stays else cross)(c, 8.2, yy - 0.52)
        say(c, 8.5, yy - 0.52, end, pos="right", color="#0F6868" if stays else "#BE123C", size="footnotesize")
