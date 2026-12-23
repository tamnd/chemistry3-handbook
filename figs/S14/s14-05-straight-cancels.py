"""S14, Chapter 5, fig:une-straight-cancels. The two arrows of carbon dioxide, and the walk along them."""

from _s14_05 import ball, page, rule, stick, vec, words
from chb.figlib import WIDE, figure


@figure("s14-05-straight-cancels", size=(WIDE, 1.5), kind="drawing",
        alt="Left, carbon dioxide: O, C and O on one line, with double bonds, and over each bond an arrow from O to C. The two arrows point toward each other. Right, "
            "the walk: step 1 goes to the left, and step 2 goes back to the start.")
def straight(c):
    page(c, WIDE, 1.5)
    x, y, far = 2.75, 2.0, 1.6
    for s in (-1, 1):
        stick(c, (x, y), (x + s * far, y), 2)
        ball(c, (x + s * far, y), "O", 0.4)
        vec(c, (x + s * (far - 0.1), y + 0.72), (x + s * 0.2, y + 0.72))
        words(c, (x + s * 0.85, y + 1.05), "1" if s > 0 else "2", size="footnotesize")
    ball(c, (x, y), "C", 0.38)
    u = 7.2
    vec(c, (u + 1.3, 2.4), (u, 2.4))
    vec(c, (u, 1.85), (u + 1.3, 1.85))
    c.segment((u + 1.3, 2.62), (u + 1.3, 1.63), color="muted", width=0.7, dash="dashed")
    c.circle((u + 1.3, 2.4), 0.09, fill="ink", color=None)
    words(c, (u + 0.65, 2.75), "1", size="footnotesize")
    words(c, (u + 0.65, 1.5), "2", size="footnotesize")
    words(c, (u + 2.2, 2.4), "start", size="footnotesize")
    words(c, (u + 2.15, 1.85), "end", size="footnotesize")
    words(c, (x, 0.45), "arrows of the bonds", size="footnotesize")
    words(c, (u + 1.0, 0.45), "the sum is zero", size="footnotesize")
    rule(c, 5.5, 0.3, 3.5)
