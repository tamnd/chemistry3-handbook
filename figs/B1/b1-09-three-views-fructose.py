"""B1, Chapter 9, fig:inh-three-views. A run with fructose in the tube, the pocket with its guest, and the law."""

import numpy as np
from _b1 import page
from _b1_08 import BRAKE as PRODUCTS
from _b1_08 import KM, RMAX, enzyme, guest, law, line, say, share
from _b1_09 import FREE, KI_1913
from _b1_10 import arrow
from chb.figlib import FULL, figure

FRUCTOSE = 83.3


def with_fructose(s0, t, start):
    """The share that has split when the tube has `start` mmol/L of fructose from the beginning: K_M and the brake of the products share one bracket."""
    f = 1 + start / KI_1913["fructose"]
    return share(s0, t, KM * f, RMAX, PRODUCTS / f)


@figure("b1-09-three-views-fructose", size=(FULL, 2.35), kind="three-views",
        alt="Three views. Left, two curves of the sugar that has been split against time; the one with fructose stays below. Middle, an enzyme with a five-sided fructose in its pocket and a sucrose that stays outside. "
            "Right, two curves of the rate against the substrate that go to the same height, the lower one with a larger K M, and the law with the bracket one plus I over K I.")
def draw(c):
    page(c, FULL, 2.35)
    x0, y0, w, h = 0.75, 1.55, 3.5, 3.35
    c.path([(x0, y0 + h + 0.2), (x0, y0), (x0 + w, y0)], width=1.1)
    t = np.linspace(0, 60, 80)
    free, slow = [share(83.3, v, KM, RMAX, PRODUCTS) for v in t], [with_fructose(83.3, v, FRUCTOSE) for v in t]
    assert all(a >= b for a, b in zip(free, slow)) and 1.15 < free[10] / slow[10] < 1.30
    for y, ink, wide in ((free, FREE, 1.8), (slow, "#DB2777", 2.4)):
        c.path([(x0 + w * a / 60, y0 + h * b / 0.5) for a, b in zip(t, y)], color=ink, width=wide)
    say(c, (x0 + 0.1, y0 + h + 0.35), "sugar split", "right", "mutedtext", gap=0)
    say(c, (x0 + w, y0), "time", 250, "mutedtext", gap=4)
    say(c, (x0 + 0.62 * w, y0 + h * 0.66), "no fructose", 165, FREE, gap=2)
    say(c, (x0 + 0.76 * w, y0 + h * 0.24), "with fructose", "center", "#DB2777")
    X, Y = 6.45, 2.85
    enzyme(c, X - 0.55, Y, 0.95, 0, "F")
    guest(c, X + 1.35, Y + 1.35, 0.95, "S", 20)
    arrow(c, (X + 1.0, Y + 0.85), (X + 0.6, Y + 0.3), "muted", 1.2)
    c.segment((X + 0.42, Y + 0.42), (X + 0.72, Y + 0.08), color="#BE123C", width=2.2)
    say(c, (X - 0.35, Y - 1.35), "fructose in the pocket", "center", "#DB2777")
    say(c, (X + 0.95, Y + 2.0), "sucrose waits", "center", "ink")
    x1, y1, w, h = 9.75, 2.55, 3.1, 2.6
    c.path([(x1, y1 + h + 0.2), (x1, y1), (x1 + w, y1)], width=1.1)

    def at(p, q):
        return x1 + w * p / 8, y1 + h * q
    c.segment(at(0, 1), at(8, 1), color="muted", width=0.8, dash="dashed")
    line(c, at, law, 0, 8, FREE, 1.8, power=1.5)
    line(c, at, lambda s: law(s, 2.42), 0, 8, "#DB2777", 2.4, power=1.5)
    assert abs(1 + FRUCTOSE / KI_1913["fructose"] - 2.42) < 0.01
    for k, ink in ((1, FREE), (2.42, "#DB2777")):
        c.segment(at(k, 0.5), at(k, 0), color=ink, width=0.9, dash="dashed")
    c.text(at(1, 0), r"$K_\mathrm{M}$", pos="below", gap=4, color=FREE)
    say(c, (at(2.42, 0)[0] - 0.05, y1 - 0.36), "larger", "right", "#DB2777", gap=0)
    say(c, at(0, 1.0), "rate", 100, "mutedtext", gap=5)
    c.text((x1 + w / 2 - 0.2, 1.25), r"$r = \displaystyle\frac{r_\mathrm{max}[\mathrm{S}]}{K_\mathrm{M}\left(1+\frac{[\mathrm{I}]}{K_\mathrm{I}}\right)+[\mathrm{S}]}$")
    for a, word in ((x0 + w / 2, "to measure"), (X + 0.1, "to think"), (x1 + w / 2, "to write")):
        say(c, (a, 0.3), word, "center", "mutedtext")
