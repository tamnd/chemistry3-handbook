"""A3, Chapter 6, fig:flm-lamp-line. The widths of the band, of the line of the hot atoms and of the light of the lamp."""

from _a3 import ANALYTE, page, tint
from _a3_06 import GLOW, bell, width_pm, words
from _a3_numbers import SODIUM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.8
HOT, LAMP = width_pm(SODIUM[0], 2500, 22.99), width_pm(SODIUM[0], 600, 22.99)
assert (round(HOT, 1), round(LAMP, 1)) == (4.4, 2.2)


@figure("a3-06-lamp-line-narrower-than-atom-line", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="An axis from minus 7 to plus 7 picometres. An even band fills the whole width and goes on for 500 picometres on each side. In the middle stands a wide bell curve, 4.4 picometres wide, "
            "for what the hot atoms can absorb, and inside it a narrower one, 2.2 picometres wide, for the light of the lamp.")
def widths(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-7, 7), (0, 1.25), box=(1.0, 1.15, 12.4, 6.0))
    (x0, y0), (x1, y1) = f(-7, 0), f(7, 1.18)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(GLOW, 0.88), color=None)
    xs = [-7 + 0.07 * k for k in range(201)]
    c.polygon([f(-7, 0), *[f(x, bell(x, 0, HOT)) for x in xs], f(7, 0)], fill=tint(ANALYTE, 0.8), color=None)
    c.polygon([f(-7, 0), *[f(x, bell(x, 0, LAMP)) for x in xs], f(7, 0)], fill=tint("#0F6868", 0.5), color=None)
    f.curve(lambda x: bell(x, 0, HOT), color=ANALYTE, width=1.8)
    f.curve(lambda x: bell(x, 0, LAMP), color="#0F6868", width=1.8, dash="dashed")
    f.axes("", "", "", "", xticks=range(-6, 7, 2), yticks=(), grid=False, over=(0.2, 0))
    words(c, 6.7, 0.3, "distance from the middle of the line, pm", color="mutedtext")
    y = f(0, 1.18)[1] + 0.72
    c.arrow((5.0, y), (0.6, y), color=GLOW, width=1.0)
    c.arrow((8.4, y), (12.8, y), color=GLOW, width=1.0)
    words(c, 6.7, y, "band of the slit:", "500 pm to each side", color=GLOW)
    words(c, 9.1, 4.1, "the hot atoms can absorb", "here: 4.4 pm", pos="right", color=ANALYTE)
    c.segment((9.0, 3.9), f(1.75, bell(1.75, 0, HOT)), color=ANALYTE, width=0.6)
    words(c, 4.3, 4.1, "light of the lamp:", "2.2 pm", pos="left", color="#0F6868")
    c.segment((4.4, 3.9), f(-1.0, bell(1.0, 0, LAMP)), color="#0F6868", width=0.6)
