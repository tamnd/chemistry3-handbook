"""P1, Chapter 7, fig:per-four-s-and-three-d. One electron outside the 18 of argon, in 4s or in 3d, for five nuclei."""

from _p1_07 import BLOCK

from chb.figlib import FULL, figure

# energy of 3d minus energy of 4s in eV, NIST ASD 5.12: K I, Ca II, Sc III, Ti IV, V V (lowest 2D and 2S levels)
GAP = (("K", 19, "", 2.670), ("Ca", 20, "+", 1.692), ("Sc", 21, "2+", -3.166), ("Ti", 22, "3+", -9.967), ("V", 23, "4+", -18.367))


@figure("p1-07-four-s-and-three-d", size=(FULL, 2.9), kind="graph",
        alt="Five columns, K, Ca+, Sc2+, Ti3+ and V4+, each with 19 electrons. The level of 4s is drawn at the same height in all. "
            "The level of 3d lies 2.7 eV above it in K, 1.7 eV above it in Ca+, 3.2 eV below in Sc2+, 10.0 below in Ti3+ and "
            "18.4 below in V4+.")
def four_s(c):
    k, assert_down = 0.24, []
    for i, (s, z, q, gap) in enumerate(GAP):
        x = 2.45 * i
        c.segment((x, 0), (x + 0.85, 0), width=2.2, color=BLOCK["s"])
        c.segment((x + 0.95, k * gap), (x + 1.8, k * gap), width=2.2, color=BLOCK["d"])
        c.segment((x + 0.85, 0), (x + 0.95, k * gap), width=0.7, color="muted", dash="dashed")
        up = gap > 0
        c.text((x + 1.38, k * gap), f"{abs(gap):.1f} eV " + ("above" if up else "below"), pos="above" if up else "below", gap=4, size="small")
        c.label((x + 0.42, 0), r"\mathrm{4s}", pos="below" if up else "above", gap=3, color=BLOCK["s"])
        c.label((x + 1.38, k * gap), r"\mathrm{3d}", pos="below" if up else "above", gap=3, color=BLOCK["d"])
        c.label((x + 0.9, 2.05), rf"_{{{z}}}\mathrm{{{s}}}" + (f"^{{{q}}}" if q else ""), pos="centre", size="normalsize")
        assert_down.append(gap)
    assert assert_down == sorted(assert_down, reverse=True) and assert_down[1] > 0 > assert_down[2]
    c.arrow((-0.7, -4.6), (-0.7, 1.6), width=0.9)
    c.label((-0.7, 1.6), "E", pos="left", gap=3)
    c.view(-1.3, 12.0, -5.2, 2.5)
