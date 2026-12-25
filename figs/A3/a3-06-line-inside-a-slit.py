"""A3, Chapter 6, fig:flm-in-slit. The line of sodium in the band of a slit, in two scales."""

from _a3 import ANALYTE, page, tint
from _a3_06 import GLOW, bell, width_pm, words
from _a3_numbers import SODIUM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.3
W = width_pm(SODIUM[0], 2500, 22.99)     # pm
assert round(W, 1) == 4.4 and round(1000 / W) in (227, 228)


@figure("a3-06-line-inside-a-slit", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two drawings. In the upper one the slit lets through an even band of light 1 nanometre wide, and the line that sodium takes out is only a thin stroke in the middle. "
            "The lower one shows a piece of 10 picometres of it: there the line is a hollow, 4.4 picometres wide at half its depth.")
def slit(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-0.7, 0.7), (0, 1), box=(1.2, 5.3, 12.4, 7.3))
    (x0, y0), (x1, y1) = f(-0.5, 0), f(0.5, 0.82)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(GLOW, 0.7), color=GLOW, width=1.1)
    f.axes("", "", "", "", xticks=(), yticks=(), grid=False, over=(0.2, 0.2))
    c.segment(f(0, 0), f(0, 0.82), color=ANALYTE, width=0.4)
    c.arrow((x0, y1 + 0.2), (x1, y1 + 0.2), color=GLOW, width=1.0, both=True)
    words(c, 6.8, y1 + 0.52, "1 nm: the band of the slit", color=GLOW)
    words(c, 1.4, 7.9, "light", pos="right", color="mutedtext")
    c.path([f(-0.012, 0), (2.4, 3.9)], color="muted", width=0.6, dash="dashed")
    c.path([f(0.012, 0), (11.2, 3.9)], color="muted", width=0.6, dash="dashed")
    g = ph.Frame(c, (-5, 5), (0, 1), box=(2.4, 1.2, 11.2, 3.9))
    xs = [-5 + 0.05 * k for k in range(201)]
    c.polygon([g(-5, 0), *[g(x, 0.82 * (1 - 0.95 * bell(x, 0, W))) for x in xs], g(5, 0)], fill=tint(GLOW, 0.7), color=None)
    g.curve(lambda x: 0.82 * (1 - 0.95 * bell(x, 0, W)), color=ANALYTE, width=1.8)
    g.axes("", "", "", "", xticks=range(-5, 6), yticks=(), grid=False, over=(0.2, 0.2))
    y = g(0, 0.82 * (1 - 0.475))[1]
    c.arrow((g(-W / 2, 0)[0], y), (g(W / 2, 0)[0], y), color=ANALYTE, width=1.1, both=True)
    words(c, 6.8, y + 0.27, "4.4 pm", color=ANALYTE)
    words(c, 6.8, 0.3, "distance from the middle of the line, pm", color="mutedtext")
