"""F4, Chapter 8, fig:chn-lab-grow. The seventh carbon at each of the six places of hexane, and the names that come out."""

from _f4_chain import MARK, SIDE, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
CLAY = "#8C5A3C"
NAMES = {1: "heptane", 2: "2-methylhexane", 3: "3-methylhexane"}


@figure("f4-08-lab-grow", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Six drawings of a row of six balls with a seventh ball in blue. At the first and the last ball it gives heptane. At the second "
            "and the fifth it gives 2-methylhexane, and at the third and the fourth it gives 3-methylhexane.")
def lab_grow(c):
    page(c, FULL, 2.15)
    d, r = 0.62, 0.15
    for place in range(1, 7):
        row, col = (0, place - 1) if place <= 3 else (1, 6 - place)
        x0, y = 0.75 + 4.45 * col, 4.1 - 2.55 * row
        at = [(x0 + d * k, y) for k in range(6)]
        p = at[place - 1]
        new = (p[0], p[1] + d)
        for a, b in zip(at, at[1:], strict=False):
            c.segment(a, b, color="muted", width=2.0)
        c.segment(p, new, color=SIDE, width=2.4)
        for q in at:
            c.circle(q, r, fill=tint(CLAY, 0.45), color="ink", width=0.8)
        c.circle(new, r, fill=tint(SIDE, 0.35), color=SIDE, width=1.1)
        c.text((p[0], y - 0.42), rf"\textbf{{{place}}}", color=MARK, size="footnotesize")
        c.text((x0 + 2.5 * d, y - 1.0), NAMES[min(place, 7 - place)])
