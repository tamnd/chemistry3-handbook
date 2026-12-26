"""P6, Chapter 10, fig:vir-squares. Two sheets of squared paper for the lab."""

from _p6_10 import FACTOR, FULL, GREY, MARK, SMALL, curve_of, f_smooth, page, words

from chb.figlib import figure


@figure("p6-10-lab-count-squares", size=(FULL, 3.6), kind="graph",
        alt="Two graphs on squared paper against the distance from zero to one nanometre. The upper one is for 300 kelvin, "
            "with a hole that goes nine squares down and a hill nearly eight squares high. The lower one is for 700 kelvin, "
            "with a similar hole and a hill three squares high.")
def fig(c):
    page(c, FULL, 3.6)
    x0, w, h, top = 1.3, 0.236, 0.2, 8.75
    for t, high, low in ((300, 8, 10), (700, 4, 10)):
        y0 = top - high * h
        for i in range(51):
            c.segment((x0 + i * w, y0 - low * h), (x0 + i * w, y0 + high * h), color=GREY, width=0.7 if i % 5 == 0 else 0.35)
        for j in range(-low, high + 1):
            c.segment((x0, y0 + j * h), (x0 + 50 * w, y0 + j * h), color=GREY, width=0.7 if j % 5 == 0 else 0.35)
            if j % 5 == 0:
                words(c, x0 - 0.12, y0 + j * h, f"{j / 100:g}".replace("-", "−"), pos="left", size=SMALL, tick=True)
        c.segment((x0, y0), (x0 + 50 * w, y0), width=1.3)
        c.path([(x0 + r * 50 * w, y0 + 100 * h * y) for r, y in curve_of(lambda r: f_smooth(r, t) * r * r, 0, 1, 500)], color=FACTOR, width=1.8, layer=MARK)
        c.path([(x0 + 36.2 * w, y0 - 7.4 * h), (x0 + 48.8 * w, y0 - 7.4 * h), (x0 + 48.8 * w, y0 - 3.6 * h), (x0 + 36.2 * w, y0 - 3.6 * h)], closed=True, color=None, fill="white", layer=MARK)
        words(c, x0 + 42.5 * w, y0 - 5.5 * h, f"argon at {t} K")
        top = y0 - low * h - 0.85
        for i in range(0, 51, 10):
            words(c, x0 + i * w, y0 - low * h - 0.25, f"{i / 50:g}", size=SMALL, tick=True)
    words(c, x0 + 25 * w, 0.4, "distance $r$ / nm")
    words(c, 0.1, 8.98, "$f(r)\\,r^2$ / nm²", pos="right", size=SMALL)
