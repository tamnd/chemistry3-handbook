"""S13, Chapter 11, fig:fam-states-at-room. Where the four halogens melt and boil, with a line at 20 °C."""

from _s13 import page
from _s13_11 import HALOGEN, card

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SOLID, LIQ, GASEOUS = "#6B7280", "#60A5FA", "#F3F4F6"
STATE = {s: "solid" if card(s).melting > 20 else "liquid" if card(s).boiling > 20 else "gas" for s in HALOGEN}
assert list(STATE.values()) == ["gas", "gas", "liquid", "solid"]


@figure("s13-11-states-at-room", size=(FULL, 3.1), panels=1, kind="graph",
        alt="Four columns on a scale from minus 250 to 250 degrees Celsius. Each is dark below its melting point, blue between melting and boiling point, and pale above. Fluorine is liquid from "
            "minus 220 to minus 188, chlorine from minus 101 to minus 34, bromine from minus 7 to 59, iodine from 114 to 185. A dashed line at 20 degrees crosses the pale part of fluorine and chlorine, the blue part of bromine and the dark part of iodine.")
def states(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0.4, 4.7), (-250, 250), box=(1.6, 0.9, 10.6, 6.9))
    f.axes("", r"\text{temperature}", "", r"\mathrm{^\circ C}", xticks=range(1, 5), xticklabels=[rf"\mathrm{{{s}}}" for s in HALOGEN], yticks=range(-200, 201, 100), grid=False)
    for k, s in enumerate(HALOGEN, 1):
        m, b = card(s).melting, card(s).boiling
        for lo, hi, colour in ((-250, m, SOLID), (m, b, LIQ), (b, 250, GASEOUS)):
            c.path([f(k - 0.3, lo), f(k + 0.3, lo), f(k + 0.3, hi), f(k - 0.3, hi)], closed=True, color="ink", width=0.6, fill=colour)
        for v, pos in ((m, "below right"), (b, "above right")):
            c.label(f(k + 0.3, v), f"{v:.0f}", pos=pos if b - m < 40 else "right", size="footnotesize", gap=2, tick=True)
    c.path([f(0.4, 20), f(4.7, 20)], color="#B91C1C", width=1.4, dash="dashed")
    c.text(f(4.7, 20), "a warm room, 20 °C", pos="right", gap=3, size="footnotesize", color="#B91C1C")
    for y, colour, words in ((190, GASEOUS, "gas"), (140, LIQ, "liquid"), (90, SOLID, "solid")):
        x0, y0 = 11.0, f(0.4, y)[1]
        c.path([(x0, y0 - 0.17), (x0 + 0.5, y0 - 0.17), (x0 + 0.5, y0 + 0.17), (x0, y0 + 0.17)], closed=True, color="ink", width=0.6, fill=colour)
        c.text((x0 + 0.65, y0), words, pos="right", gap=0, size="footnotesize")
