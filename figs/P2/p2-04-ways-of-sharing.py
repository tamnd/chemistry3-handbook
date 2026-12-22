"""P2, Chapter 4, fig:why-ways-of-sharing. The splits of 50 packets between two solids: how often the simulation
two-blocks finds each one, and the count of the ways."""

from pathlib import Path

from _p2_04 import SURR, ways

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

OUT = Path(__file__).resolve().parents[2] / "sims" / "P2" / "two-blocks" / "out"


@figure("p2-04-ways-of-sharing", size=(FULL, 2.4), panels=2, aspect="auto", share=False, kind="graph",
        alt="Two bar charts of how often solid A holds a number of the 50 packets, with dots for the count of the ways; bars "
            "and dots agree. With 25 and 25 places the peak is at 25 packets. With 10 and 40 places it is near 10.")
def ways_of_sharing(*panels):
    for c, folder, na, nb in zip(panels, ("equal", "unequal"), (25, 10), (25, 40), strict=True):
        t = pl.read_table(OUT / folder / "histogram.csv")
        pl.plot_frame(c, -1, 51, 0, 0.125, x="", y="", xticks=(0, 10, 25, 40, 50), yticks=(0, 0.05, 0.10),
                      yticklabels=("0", "0.05", "0.10"))
        for k, got, want in zip(t["packets_a"], t["share_of_steps"], t["share_of_ways"], strict=True):
            exact = ways(na, int(k)) * ways(nb, 50 - int(k)) / ways(50, 50)
            assert abs(want - exact) < 1e-6 and abs(got - exact) < 0.004, (k, got, exact)
            if got > 1e-4:
                c.polygon([(k - 0.45, 0), (k + 0.45, 0), (k + 0.45, got), (k - 0.45, got)], fill=tint(SURR, 0.6), color=SURR, width=0.3)
            if exact > 4e-4:
                c.point((k, exact), color="ink", r=1.0)
        mean = 50 * na / 50
        c.helper((mean, 0), (mean, 0.113))
        c.text((mean, 0.113), f"{mean:.0f}", pos="above", gap=2)
        c.caption = f"packets in A, for {na} and {nb} places"
