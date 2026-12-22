"""P2, Chapter 9, fig:buf-many-protons. Two acids with three protons each: one shows two jumps, the other shows one."""

from _p2_09 import CITRIC, titrate

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

PHOSPHORIC = tuple(10 ** -k for k in (2.15, 7.21, 12.34))   # iupac2026
assert [round(titrate(v, PHOSPHORIC), 2) for v in (12.5, 25, 37.5, 50, 75)] == [2.29, 4.71, 7.21, 9.66, 12.17]
assert [round(titrate(v, CITRIC), 2) for v in (25, 50, 75)] == [3.67, 5.03, 9.04]


@figure("p2-09-many-protons", size=(FULL, 3.1), kind="graph", aspect="auto",
        alt="The pH against the volume of sodium hydroxide for 25 mL of two acids with three protons, all 0.10 mol/L. "
            "Phosphoric acid jumps at 25 mL around 4.7 and at 50 mL around 9.7, and at 75 mL there is no jump. Citric acid "
            "climbs evenly and jumps once, at 75 mL around 9.0.")
def many_protons(c):
    pl.plot_frame(c, 0, 100, 0, 14, x="\\mathrm{NaOH\\ added}", y="\\mathrm{pH}", xunit="mL", xticks=(0, 25, 50, 75, 100),
                  yticks=range(0, 15, 2))
    grid = [k / 5 for k in range(501)]
    c.curve([(v, titrate(v, PHOSPHORIC)) for v in grid], color="accent", width=1.8)
    c.curve([(v, titrate(v, CITRIC)) for v in grid], color="ink", width=1.4, dash="dashed")
    for v, ks in ((25, PHOSPHORIC), (50, PHOSPHORIC), (75, CITRIC)):
        c.point((v, titrate(v, ks)), color="ink", r=2.8)
        c.label((v, titrate(v, ks)), f"{titrate(v, ks):.1f}", pos="right" if ks is CITRIC else "above left", tick=True, gap=5)
    c.label((57, titrate(57, PHOSPHORIC)), "\\mathrm{H_3PO_4}", pos="above left", tick=True, gap=6)
    c.label((58, titrate(58, CITRIC)), "\\mathrm{citric\\ acid}", pos="below right", tick=True, gap=6)
