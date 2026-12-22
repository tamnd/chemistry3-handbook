"""F3, Chapter 10, fig:odd-shifted-point. A display with 2.895 and a page with 28.95."""

from _f3_10 import FAR, READ, tint

from chb.figlib import WIDE, figure


@figure("f3-10-shifted-point", size=(WIDE, 1.9), kind="drawing",
        alt="Left: an instrument with the display 2.895. Right: a page of a notebook with the results 3.03, 3.03, 28.95 and 3.77 "
            "under each other. The 28.95 is red-brown. An arrow goes from the display to it, with the words: the point has moved.")
def shifted_point(c):
    c.rounded_rect(0, 0, 2.6, 1.9, 0.12, width=0.9, fill=tint("ink", 0.88))
    c.rounded_rect(0.35, 0.95, 2.25, 1.6, 0.06, width=0.8, fill="white")
    c.label((1.3, 1.275), "2.895", pos="center", size="large")
    for x in (0.6, 1.07, 1.54, 2.0):
        c.circle((x, 0.45), 0.12, width=0.7, fill="white")
    c.polygon([(5.3, -0.35), (8.0, -0.35), (8.0, 2.25), (5.3, 2.25)], fill="#FBF9F3", color="muted", width=0.8)
    for k in range(5):
        c.segment((5.3, 1.7 - 0.5 * k), (8.0, 1.7 - 0.5 * k), color="light", width=0.6)
    c.segment((5.75, -0.35), (5.75, 2.25), color=READ, width=0.5)
    for k, v in enumerate(("3.03", "3.03", "28.95", "3.77")):
        c.label((6.0, 1.9 - 0.5 * k), v, pos="right", color=FAR if k == 2 else "ink", gap=0)
    c.arrow((2.8, 1.2), (5.6, 0.92), color=FAR, width=0.9)
    c.text((4.1, 1.5), "the point has moved", pos="center", color=FAR)
