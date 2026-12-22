"""P2, Chapter 4, fig:why-quanta. Two solids of 25 places share 50 packets of energy (the simulation two-blocks).

The still picture of interactive/quanta-in-two-solids.
"""

from pathlib import Path

from _p2_04 import SURR, blocks

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

OUT = Path(__file__).resolve().parents[2] / "sims" / "P2" / "two-blocks" / "out" / "equal"
places, trace = pl.read_table(OUT / "places.csv"), pl.read_table(OUT / "trace.csv")
RUNS = ("packets_a_1", "packets_a_2", "packets_a_3")
assert [sum(n > 0 for n, s in zip(places["before"], places["solid"], strict=True) if s == k) for k in (0, 1)] == [21, 9]
assert (trace[RUNS[0]][0], trace[RUNS[0]][-1]) == (40, 27) and len(trace["step"]) == 1001


@figure("p2-04-quanta-in-two-solids", size=(FULL, 2.75), panels=2, ratios=(5, 4), aspect="auto", share=False, kind="graph",
        alt="Left, two solids drawn as grids of 25 places with dots for packets of energy: at the start 40 packets in solid "
            "A and 10 in solid B, after 1000 steps 27 and 23. Right, the packets in solid A against the steps for three "
            "runs: they fall from 40 and then go up and down around 25.")
def quanta(a, b):
    a.view(-1.6, 12.6, -1.3, 12.4)
    for k, column in enumerate(("before", "after")):
        x = 0.4 + k * 6.6
        n = [int(v) for v in places[column]]
        blocks(a, x, 11.0, n[:25], SURR)
        blocks(a, x, 5.4, n[25:], "accent")
        a.text((x + 2.5, 11.6), ("at the start", "after 1000 steps")[k], pos="center", color="muted")
        a.text((x + 2.5, -0.35), f"A: {sum(n[:25])}, B: {sum(n[25:])}", pos="center")
    a.text((0.1, 8.5), "A", pos="left", color=SURR)
    a.text((0.1, 2.9), "B", pos="left", color="accent")
    pl.plot_frame(b, 0, 1000, 0, 50, x="", y="", xticks=(0, 500, 1000), yticks=(0, 25, 50))
    b.helper((0, 25), (1000, 25))
    for name, colour, width in zip(RUNS, (SURR, "muted", "ink"), (1.3, 0.8, 0.6), strict=True):
        b.path(list(zip(trace["step"], trace[name], strict=True))[::5], color=colour, width=width)
    b.text((500, 46), "packets in solid A", pos="center")
    a.caption, b.caption = "one dot is one packet", "steps"
