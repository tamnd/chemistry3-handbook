"""Q2, Chapter 9, fig:spr-count-half. Which atoms of a chain count as a far pair."""

from _q2_09 import FIELD, FULL, GRADIENT, GREY, MARK, page, tint, words

from chb.figlib import figure


@figure("q2-09-one-two-three-four", size=(FULL, 2.3), kind="drawing",
        alt="A zigzag chain of five balls with the numbers 1 to 5. From ball 1 three arcs go to the others. The arcs to 2 and to 3 are grey and "
            "dashed with the words not counted. The arc to 4 is thin with the words counted in part. The arc to 5 is thick with the words "
            "counted in full.")
def fig(c):
    page(c, FULL, 2.3)
    at = [(1.5 + 2.3 * i, 1.5 + 0.75 * (i % 2)) for i in range(5)]
    for p, q in zip(at, at[1:]):
        c.segment(p, q, color=GREY, width=2.2)
    for i, (x, y) in enumerate(at):
        c.circle((x, y), 0.3, color="ink", width=0.9, fill="white" if i else tint(FIELD, 0.6), layer=MARK)
        words(c, x, y, str(i + 1))
    for j, hue, w, dash, high in ((2, GRADIENT, 1.1, "dash dot", 4.15), (3, GRADIENT, 2.2, "solid", 5.35)):
        (x0, y0), (x1, y1) = at[0], at[j + 1]
        y0, y1 = y0 + 0.38, y1 + 0.38
        pts = [(x0 + (x1 - x0) * t / 40, (1 - t / 40) ** 2 * y0 + 2 * t / 40 * (1 - t / 40) * (2 * high - (y0 + y1) / 2) + (t / 40) ** 2 * y1) for t in range(41)]
        c.path(pts, color=hue, width=w, dash=dash, arrow="->")
    words(c, 6.0, 3.64, "in part", color=GRADIENT)
    words(c, 8.2, 5.05, "in full", pos="right", color=GRADIENT)
    c.segment((1.5, 0.75), (6.1, 0.75), color=GREY, width=1.0, dash="dashed")
    words(c, 3.8, 0.35, "1 with 2 and 3: not counted", color=GREY)
