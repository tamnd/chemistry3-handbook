"""S13, Chapter 10, fig:tre-trend-has-holes. Down two columns: potassium is larger than sodium, gallium is hardly larger than aluminium."""

from _s13_10 import DOWN, RADIUS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

DIP = "#B3471B"
ONE, THIRTEEN = "Li Na K Rb".split(), "B Al Ga In".split()
assert [RADIUS[s] for s in ONE + THIRTEEN] == [128, 166, 203, 220, 84, 121, 122, 142]


@figure("s13-10-trend-has-holes", size=(WIDE, 2.6), kind="graph",
        alt="The radius in picometres against the row, for two columns. Column 1 climbs at each step: lithium 128, sodium 166, potassium 203, rubidium 220. "
            "Column 13 climbs from boron 84 to aluminium 121, stays nearly level to gallium 122, and climbs again to indium 142.")
def holes(c):
    f = ph.Frame(c, (1.5, 5.7), (0, 250), box=(0, 0, 7.6, 4.0))
    f.axes(r"\text{row}", r"\text{radius}", "", "pm", xticks=range(2, 6), yticks=range(0, 251, 50), grid=False)
    for names, colour, k in ((ONE, DOWN, "above"), (THIRTEEN, "#475569", "below")):
        f.curve((range(2, 6), [RADIUS[s] for s in names]), color=colour, width=1.0)
        for n, s in enumerate(names, 2):
            here = DIP if s == "Ga" else colour
            c.point(f(n, RADIUS[s]), color=here, r=3.0 if s == "Ga" else 2.4)
            c.label(f(n, RADIUS[s]), rf"\mathrm{{{s}}}\ {RADIUS[s]}", pos=k, gap=3.5, size="footnotesize", color=here if s == "Ga" else "ink")
