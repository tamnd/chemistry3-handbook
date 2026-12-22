"""P1, Chapter 5, fig:lin-crowd-at-the-limit. The lines of the Balmer series from n = 3 to 30, computed with R_H and given
in air, and the end of the series at 364.6 nm. The lower strip is a part of the upper one, nine times wider."""

from _p1_05 import AIR, R_H, Strip, colour, line_h

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

LIMIT = 4e9 / R_H / AIR
W = {m: line_h(2, m) / AIR for m in range(3, 31)}
assert round(LIMIT, 1) == 364.6 and round(W[7], 1) == 397.0 and round(W[8], 1) == 388.9
LILAC = "#B9A7E8"                                                       # the eye does not see these lines


def draw(c, s, ms, width):
    for m in ms:
        w = W[m]
        c.segment((s.x(w), s.y0), (s.x(w), s.y1), color=colour(w, 0.95) if w > 400 else LILAC,
                  width=max(0.35, width * (3 / m) ** 0.7))


@figure("p1-05-crowd-at-the-limit", size=(FULL, 2.45), kind="spectrum",
        alt="Two strips. The upper one shows the lines of hydrogen from 356 to 680 nanometres, far apart at the red end and "
            "closer and closer toward the ultraviolet. The lower one shows 363 to 399 nanometres, with lines for n equal to "
            "7, 8, 9, 10 and more that crowd together and end at 364.6 nanometres.")
def crowd_at_the_limit(c):
    a = Strip(c, 0, 13.3, 2.9, 3.9, lo=356, hi=680).ground()
    draw(c, a, W, 2.0)
    a.scale((400, 500, 550, 600, 650), words=False)
    for m in (3, 4, 5, 6):
        c.text((a.x(W[m]), 3.9), f"n = {m}" if m == 3 else str(m), pos="above", gap=3, size="footnotesize")
    b = Strip(c, 0, 13.3, 0, 1.0, lo=363, hi=399).ground()
    draw(c, b, range(7, 31), 2.6)
    b.scale(range(365, 400, 5))
    c.text((b.x(W[7]) - 0.08, 0.5), "7", pos="left", gap=1, size="footnotesize", color="white")
    for m in range(8, 13):
        c.text((b.x(W[m]), 1.0), str(m), pos="above", gap=2, size="footnotesize")
    for w, x in ((363, 0), (399, 13.3)):
        c.segment((a.x(w), 2.9), (x, 1.0), color="muted", width=0.5, dash="dashed")
    c.segment((b.x(LIMIT), -0.02), (b.x(LIMIT), 1.45), color="accent", width=1.1)
    c.text((b.x(LIMIT) - 0.1, 1.45), "the end, 364.6", pos="above right", gap=1, size="footnotesize", color="accent")
