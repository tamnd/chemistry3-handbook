"""S13, Chapter 1, fig:ray-lab-graph. An example of the graph of the home lab. The counts are made up and not measured."""

from _s13_01 import ELECTRON, WIDE, figure
from chb.figlib import physics as ph

COUNTS = {0: (0, 0, 0), 5: (4, 7, 5), 10: (10, 8, 13), 20: (17, 14, 20), 40: (19, 16, 22)}        # simulated, chosen by us


@figure("s13-01-lab-paper-graph", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="An example graph, simulated. The mean number of bits over the number of rubs: 0 at 0 rubs, about 5 at 5, about 10 at 10, 17 at 20 "
            "and 19 at 40 rubs. A bar at each point goes from the smallest to the largest count. The line rises first and then gets flat.")
def graph(c):
    ph.plot_frame(c, 0, 42, 0, 25, x=r"\text{rubs}", y=r"\text{bits of paper that hang}", xticks=[0, 5, 10, 20, 30, 40], yticks=[0, 5, 10, 15, 20, 25])
    mean = [(x, sum(v) / 3) for x, v in COUNTS.items()]
    c.path(mean, color="muted", width=0.9, dash="dashed")
    for x, v in COUNTS.items():
        c.segment((x, min(v)), (x, max(v)), color=ELECTRON, width=1.0)
    for p in mean:
        c.point(p, color=ELECTRON, r=2.6)
    c.text((26, 6), "simulated, not measured", pos="right", gap=0, color="mutedtext")
