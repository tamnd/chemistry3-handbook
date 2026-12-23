"""P3, Chapter 1, fig:zer-lab-page. The page of the reader, with the four points of carbon dioxide for the bath of metal."""

from _p3 import STRUT
from _p3_01 import ratios

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

POINTS = ratios("p_505_bar")["carbon dioxide"]
assert [round(q, 5) for _, q in POINTS] == [1.85125, 1.85349, 1.85574, 1.85799]


@figure("p3-01-lab-page-gas-thermometer", size=(FULL, 3.3), kind="graph", aspect="auto",
        alt="An empty page for a graph: the ratio of the pressures from 1.848 to 1.859 against the density from 0 to 0.04 moles per litre. Four points of carbon dioxide are drawn in, from 1.8513 to "
            "1.8580. A bar along the whole left edge, at density zero, shows where to read the result.")
def lab_page(c):
    ph.plot_frame(c, 0, 0.045, 1.848, 1.859, x=r"\rho", xunit="mol/L", y="p/p_3", xticks=(0, 0.01, 0.02, 0.03, 0.04), yticks=[1.848 + 0.001 * k for k in range(12)],
                  yticklabels=[f"{1.848 + 0.001 * k:.3f}" if k % 2 == 0 else "" for k in range(12)])
    for k in range(1, 18):
        if k % 4:
            c.segment((0.0025 * k, 1.848), (0.0025 * k, 1.859), color="light", width=0.35, layer=0)
    c.points(POINTS, color="series2", r=2.6)
    c.text((0.0385, 1.8580), STRUT + "carbon dioxide", pos="left", color="series2", gap=0)
    c.text((0.022, 1.8492), STRUT + "your points: helium and nitrogen", color="mutedtext")
    c.text((0.0012, 1.8565), STRUT + "read here, at the edge", pos="right", gap=0)
    c.segment((0.0004, 1.8482), (0.0004, 1.8588), color="ink", width=2.2)
