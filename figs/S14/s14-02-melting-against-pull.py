"""S14, Chapter 2, fig:giv-melting-against-pull. The melting points of eight salts over the pull of two neighbours."""

from _s14_02 import MARK, PUSH, STRUT, page, salts

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NEAR = {"KBr": "below", "KCl": "above", "AgBr": "below", "NaCl": "above", "AgCl": "below right", "NaF": "above", "CaO": "above", "MgO": "above"}


def points():
    """The pull number and the melting point in degrees C of each salt."""
    rows = salts()
    half = {r["salt"]: 100 * float(r["cell_edge_angstrom"]) / 2 for r in rows}
    out = {}
    for r in rows:
        t = float(r["melting"]) - (273.15 if r["unit"] == "K" else 0)
        out[r["salt"]] = (int(r["charge"]) ** 2 * half["NaCl"] / half[r["salt"]], t)
    return out


@figure("s14-02-melting-against-pull", size=(FULL, 2.75), kind="graph",
        alt="A graph in two parts. To the right the pull of two neighbours, upward the melting point in degrees C. KBr, KCl, NaCl and NaF rise from 734 to 996 degrees, "
            "CaO and MgO stand far to the right at 2614 and 2852 degrees. AgBr and AgCl lie low, at 430 and 455 degrees.")
def melting_against_pull(c):
    page(c, FULL, 2.75)
    ticks = (0, 500, 1000, 1500, 2000, 2500, 3000)
    f = ph.Frame(c, (0.8, 1.3), (0, 3000), box=(1.4, 1.0, 7.6, 6.2))
    g = ph.Frame(c, (4.5, 5.5), (0, 3000), box=(8.4, 1.0, 12.7, 6.2))
    f.axes("", "", xticks=(0.8, 0.9, 1.0, 1.1, 1.2, 1.3), yticks=ticks, over=(0.0, 0.2))
    for t in ticks:
        c.segment(g(4.5, t), g(5.5, t), color="light", width=0.5)
    c.path([g(4.5, 0), (13.1, 1.0)], color="ink", width=0.9, arrow="->")
    for t in (4.5, 5.0, 5.5):
        c.segment(g(t, 0), g(t, 3000), color="light", width=0.5)
        c.label(g(t, 0), f"{t:.1f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for x in (7.85, 8.05):
        c.segment((x - 0.07, 0.82), (x + 0.07, 1.18), color="ink", width=1.0)
    c.text((6.9, 0.22), STRUT + "pull of two neighbours, NaCl has 1")
    c.text((1.5, 6.62), STRUT + "melting point, in °C", pos="right", gap=0)
    for name, (x, t) in points().items():
        p = (f if x < 2 else g)(x, t)
        silver = name.startswith("Ag")
        c.circle(p, 0.09, color=PUSH if silver else MARK, fill="white" if silver else MARK, width=1.5)
        c.label(p, rf"\mathrm{{{name}}}", pos=NEAR[name], color=PUSH if silver else "ink", gap=5)
