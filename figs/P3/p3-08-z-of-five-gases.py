"""P3, Chapter 8, fig:fug-five-gases. pV/(RT) of five gases at 298.15 K, up to 100 bar and up to 1000 bar."""

from _p3_08 import COL, LINES, TEX, R, boil, line, page, physics, smooth, words

from chb.figlib import FULL, figure

T = 298.15
ORDER = ("He", "H2", "N2", "CH4", "CO2")


def pieces(gas):
    """The line of a gas as pieces of (p, pV/(RT)); carbon dioxide has a jump where it becomes liquid."""
    rows = [(p, p * v / (R * T), s) for p, v, s in LINES[gas, T]]
    if gas != "CO2":
        return [smooth(*zip(*[(0.0, 1.0)] + [r[:2] for r in rows]))]
    p, vl, vg = boil(T)
    gas_side = [(0.0, 1.0)] + [r[:2] for r in rows if r[2] == "vapor" and r[0] < p - 0.1] + [(p, p * vg / (R * T))]
    liquid = [(p, p * vl / (R * T))] + [r[:2] for r in rows if r[2] == "liquid" and r[0] > p + 0.1]
    return [smooth(*zip(*gas_side)), [gas_side[-1], liquid[0]], smooth(*zip(*liquid))]


@figure("p3-08-z-of-five-gases", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Two graphs of pV/(RT) at 25 degrees. Up to 100 bar helium and hydrogen climb straight to 1.05 and 1.06, nitrogen stays near 1, methane sinks to 0.85, and carbon dioxide "
            "sinks to 0.67 and drops to 0.16 at 64 bar. Up to 1000 bar all five climb, to between 1.4 and 2.1.")
def five(c):
    page(c, FULL, 3.3)
    a = physics.Frame(c, (0, 100), (0, 1.2), box=(0.9, 1.1, 5.4, 7.4))
    b = physics.Frame(c, (0, 1000), (0, 2.2), box=(7.3, 1.1, 11.8, 7.4))
    a.axes("", "", "", "", xticks=(0, 50, 100), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"])
    b.axes("", "", "", "", xticks=(0, 500, 1000), yticks=(0, 0.5, 1, 1.5, 2))
    for f in (a, b):
        c.segment(tuple(f(0, 1)), tuple(f(f.xr[1], 1)), color="ink", width=0.9, dash="dashed")
        for g in ORDER:
            for k, piece in enumerate(pieces(g)):
                line(c, f, piece, COL[g], 1.6 if k != 1 else 1.0, "solid" if k != 1 else "dotted")
    zs = {g: pieces(g)[-1][-1][1] for g in ORDER}
    for g, dy in (("H2", 0.24), ("He", 0.02), ("N2", -0.2), ("CH4", 0), ("CO2", 0)):
        z = [q[1] for q in pieces(g)[-1] if abs(q[0] - 100) < 0.01][0]
        words(c, 5.52, a(0, z)[1] + dy, TEX[g], COL[g], pos="right")
    for g, y in {g: b(0, z)[1] for g, z in zs.items()}.items():
        words(c, 11.92, y + {"CH4": -0.12, "N2": 0.14, "CO2": 0, "H2": 0.12, "He": -0.1}[g], TEX[g], COL[g], pos="right")
    words(c, 0.1, 7.85, r"$pV_\mathrm{m}/(RT)$", "mutedtext", pos="right")
    words(c, 6.5, 7.85, r"$pV_\mathrm{m}/(RT)$", "mutedtext", pos="right")
    for x in (3.15, 9.55):
        words(c, x, 0.35, "pressure in bar")
