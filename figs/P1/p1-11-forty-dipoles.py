"""P1, Chapter 11, fig:sha-forty-dipoles. The dipole moments of the 40 molecules, as a histogram of formulas."""

from _p1_11d import FORTY, stack

from chb.figlib import FULL, figure

POLAR = {row[0]: row[5] for row in FORTY if row[5]}
ZERO = [row[0] for row in FORTY if not row[5]]


@figure("p1-11-forty-dipoles", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The formulas of 40 molecules by their dipole moment. 16 stand in a box at exactly zero. The others spread from "
            "0.17 debye for N2O to 2.98 debye for HCN. Many polar ones are weak: ten of 24 lie below 0.75 debye.")
def forty_dipoles(c):
    for k, name in enumerate(ZERO):
        c.label((-0.62 + 0.3 * (k % 2), 7.5 - k // 2), r"\mathrm{" + name + "}", pos="center")
    c.polygon([(-0.8, 0.05), (-0.14, 0.05), (-0.14, 8.1), (-0.8, 8.1)], color="muted", width=0.8)
    c.text((-0.47, 8.1), "exactly zero", pos="above", color="mutedtext")
    # Short names stand beside long ones, so that no two formulas touch.
    order = {"H_2O_2": 0, "CH_3Cl": 1, "H_2O": 2, "SO_2": 0, "BrF_5": 1, "CH_3OH": 2, "CH_2Cl_2": 3, "C_2H_5OH": 4}
    high = stack(c, sorted(((n, v - 0.125) for n, v in POLAR.items()), key=lambda p: (order.get(p[0], len(p[0])), p[0])), 0.25, 1.0)
    assert sum(high.values()) == 24 and sum(v < 0.75 for v in POLAR.values()) == 10
    assert min(POLAR, key=POLAR.get) == "N_2O" and max(POLAR, key=POLAR.get) == "HCN"
    c.path([(-0.8, 0), (3.1, 0)], color="ink", width=0.8)
    for x in (0, 0.5, 1, 1.5, 2, 2.5, 3):
        c.tick((x - 0.125, 0), (0, 1))
        c.label((x - 0.125, 0), f"{x:g}", pos="below", tick=True)
    c.text((1.4, -1.75), "dipole moment in debye", pos="center")
