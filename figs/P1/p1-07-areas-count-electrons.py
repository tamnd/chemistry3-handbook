"""P1, Chapter 7, fig:per-areas-count-electrons. Where each ridge starts, and how many electrons it takes in."""

from _p1_07 import LEVELS, RIDGE, fill, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el


@figure("p1-07-areas-count-electrons", size=(FULL, 2.3), kind="graph",
        alt="A strip with the first nineteen elements in a row. Under it stand bars, one for each subshell: 1s takes in the "
            "electrons 1 and 2, 2s the electrons 3 and 4, 2p the electrons 5 to 10, 3s 11 and 12, 3p 13 to 18, and at 19 a new "
            "bar begins. The lengths are 2, 2, 6, 2 and 6.")
def areas(c):
    held, start = fill(18), 1
    for z in range(1, 20):
        c.label((z - 0.5, 1.25), str(z), pos="center", size="footnotesize", color="muted", tick=True)
        c.label((z - 0.5, 0.6), rf"\mathrm{{{el.SYMBOLS[z - 1]}}}", pos="center")
    for name, n in held.items():
        first = next(el.element(s).number for s, r in LEVELS.items() if name in r)
        assert first == start                                # the bar begins where the measured ridge begins
        x0, x1, colour = start - 1, start - 1 + n, RIDGE[name]
        c.polygon([(x0 + 0.06, -1.35), (x1 - 0.06, -1.35), (x1 - 0.06, 0), (x0 + 0.06, 0)], fill=tint(colour, 0.75), color=colour,
                  width=0.9)
        c.label(((x0 + x1) / 2, -0.42), rf"\mathrm{{{name}}}", pos="center")
        c.label(((x0 + x1) / 2, -0.98), str(n), pos="center", color=colour)
        start += n
    c.polygon([(18.06, -1.35), (19.4, -1.35), (19.4, 0), (18.06, 0)], fill="white", color="muted", width=0.8, dash="dashed")
    c.text((18.72, -0.68), "?", pos="center")
    c.text((-0.2, 1.25), "electron number", pos="left")
    c.text((-0.2, 0.6), "new in element", pos="left")
    c.text((-0.2, -0.42), "goes into", pos="left")
    c.text((-0.2, -0.98), "which takes in", pos="left")
    c.view(-3.9, 19.6, -1.6, 1.7)
