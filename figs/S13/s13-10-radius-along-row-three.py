"""S13, Chapter 10, fig:tre-radius-along-row-three. The radii from sodium to argon with their spread."""

from _s13_10 import ALONG, RADIUS, ROWS, SPREAD, Z

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

NAMES = ROWS[3]
assert (SPREAD["Ar"], SPREAD["Cl"], SPREAD["Na"]) == (10, 4, 9)


@figure("s13-10-radius-along-row-three", size=(WIDE, 2.6), kind="graph",
        alt="The radius in picometres for the eight elements of row 3, with a bar for the spread. Sodium 166, magnesium 141, aluminium 121, silicon 111, phosphorus 107, sulfur 105, chlorine "
            "102, argon 106 with a long bar of 10 up and down. The steps get smaller and smaller.")
def row(c):
    f = ph.Frame(c, (10.4, 18.6), (0, 200), box=(0, 0, 7.6, 4.0))
    f.axes("Z", r"\text{radius}", "", "pm", xticks=range(11, 19), yticks=range(0, 201, 50), grid=False)
    pts = [(Z[s], RADIUS[s]) for s in NAMES]
    f.curve(([p[0] for p in pts], [p[1] for p in pts]), color=ALONG, width=1.0)
    for s, (z, r) in zip(NAMES, pts, strict=True):
        c.segment(f(z, r - SPREAD[s]), f(z, r + SPREAD[s]), color="ink", width=0.9)
        c.point(f(z, r), color=ALONG, r=2.4)
        c.label(f(z, r + SPREAD[s]), rf"\mathrm{{{s}}}", pos="above", gap=2.5)
        c.label(f(z, r - SPREAD[s]), str(r), pos="below", gap=2.5, size="footnotesize")
