"""A3, Chapter 7, fig:ift-three-things. The same light back, a little less, a little more."""

from _a3_07 import GREEN, ONE, page, panel, say
from chb.figlib import FULL, figure


@figure("a3-07-three-things-light-can-do", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three columns, each with a low and a high level of a molecule that vibrates. In the first the arrow of the light goes up and comes back to the same level. "
            "In the second it comes back to the higher level and is shorter. In the third it starts at the higher level, comes back to the lower one and is longer.")
def three_things(c):
    page(c, FULL, 3.0)
    low, high, top = 1.6, 2.55, 5.3
    for k, (title, start, end, words) in enumerate((("the same light back", low, low, "nearly always"), ("a little less", low, high, "one in a million"), ("a little more", high, low, "rarer still"))):
        x0 = 0.1 + 4.48 * k
        panel(c, x0, 0.1, x0 + 4.3, 7.5)
        say(c, x0 + 2.15, 7.1, title, bold=True)
        for y in (low, high):
            c.segment((x0 + 0.5, y), (x0 + 3.8, y), color="ink", width=1.6)
        up = start + top - low
        c.segment((x0 + 0.5, up), (x0 + 3.8, up), color="muted", width=0.9, dash="dashed")
        c.arrow((x0 + 1.4, start), (x0 + 1.4, up), color=GREEN, width=2.0)
        c.arrow((x0 + 2.7, up), (x0 + 2.7, end), color=(GREEN, "#A16207", ONE)[k], width=2.0)
        say(c, x0 + 1.15, 4.4, "in", pos="left", small=True)
        say(c, x0 + 2.95, 4.4, "out", pos="right", small=True)
        say(c, x0 + 2.15, 0.65, words, hue="muted")
