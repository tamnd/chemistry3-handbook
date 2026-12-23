"""F3, Chapter 11, fig:man-squares-of-a-trial. The two parts of the scatter as the short sides of a triangle."""

from _f3_11 import BOTH, E_BOTH, E_IN, E_OUT, IN, OUT, S_BOTH, S_IN, S_OUT, tint

from chb.figlib import FULL, figure


@figure("f3-11-squares-of-a-trial", size=(FULL, 1.75), aspect="equal", kind="drawing",
        alt="Two triangles with a right angle, drawn to the same scale. In the left one the short sides are 27.6 and 6.4 and the long side is 28.4. "
            "In the right one the short sides are 12.9 and 6.8 and the long side is 14.6.")
def squares_of_a_trial(c):
    for x0, inside, between, both, words in ((0.0, S_IN, S_OUT, S_BOTH, "all nine"), (4.4, E_IN, E_OUT, E_BOTH, "without L137")):
        k = 0.125
        a, b, d = (x0, 0), (x0 + k * between, 0), (x0 + k * between, k * inside)
        c.polygon([a, b, d], fill=tint(BOTH, 0.88), color=tint(BOTH, 0.88), width=0.2)
        c.path([(b[0] - 0.12, 0), (b[0] - 0.12, 0.12), (b[0], 0.12)], width=0.5, color="muted")
        c.segment(a, b, color=OUT, width=1.8)
        c.segment(b, d, color=IN, width=1.8)
        c.segment(a, d, color=BOTH, width=1.8)
        c.label(((a[0] + b[0]) / 2, 0), rf"s_\mathrm{{L}} = {between:.1f}", pos="below", color=OUT, gap=4)
        c.label((b[0], d[1] / 2), rf"s_\mathrm{{r}} = {inside:.1f}", pos="right", color=IN, gap=4)
        c.label(((a[0] + d[0]) / 2, d[1] / 2), rf"s_\mathrm{{R}} = {both:.1f}", pos="above left", color=BOTH, gap=4)
        c.text(((a[0] + b[0]) / 2, -0.62), words, pos="center")
