"""S14, Chapter 6, fig:shp-angles-shrink. The measured angles of methane, ammonia, water and hydrogen sulfide."""

from _s14 import MARK
from _s14_06 import ANGLE, IDEAL, mol, near

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

NAMES = [("CH4", "CH_4", 0, "methane", (2, 1, 3)), ("NH3", "NH_3", 1, "ammonia", (2, 1, 3)), ("H2O", "H_2O", 2, "water", (2, 1, 3)),
         ("H2S", "H_2S", 2, "hydrogen-sulfide", (2, 1, 3))]


@figure("s14-06-angles-shrink", size=(WIDE, 2.5), kind="graph",
        alt="A graph with the angle between two bonds upward, from 85 to 115 degrees. Points: methane 109.5, ammonia 106.7, water 104.5 and "
            "hydrogen sulfide 92.1 degrees. A dashed line at 109.5 degrees is the ideal angle. The last point is far below the others.")
def shrink(c):
    c.view(0, 2.54 * WIDE, 0, 2.54 * 2.5)
    f = ph.Frame(c, (0, 4), (85, 115), box=(1.7, 1.45, 10.2, 5.75))
    f.axes("", r"\text{angle}", "", r"^\circ", xticks=[], yticks=[90, 95, 100, 105, 110], grid=False)
    c.path([f(0, IDEAL), f(4, IDEAL)], color="muted", width=1.0, dash="dashed")
    c.text(f(4, IDEAL), "ideal, 109.5°", pos="above left", size="footnotesize", color="mutedtext")
    for k, (key, tex, pairs, name, triple) in enumerate(NAMES):
        near(c, mol(name), triple, ANGLE[key])
        x, y = k + 0.5, ANGLE[key]
        if y < IDEAL - 0.1:
            c.segment(f(x, IDEAL), f(x, y), color="#B45309", width=2.2)
        f.point(x, y, color=MARK, r=3.0)
        c.label(f(x, y), rf"{y}^\circ", pos="below", gap=6, size="small")
        c.label((f(x, 85)[0], 1.1), rf"\mathrm{{{tex}}}", pos="center", size="small")
        c.text((f(x, 85)[0], 0.65), f"{pairs or 'no'} lone pair{'s' if pairs != 1 else ''}", size="footnotesize")
        c.text((f(x, 85)[0], 0.25), f"row {3 if key == 'H2S' else 2}", size="footnotesize", color="mutedtext")
