"""S14, Chapter 12, fig:des-overlap-of-kinds. From the lowest to the highest melting point of each kind, and one line at 801 degrees."""

from _s14_12 import COLOUR, KINDS, MARK, NAME, badge, page, thirty, tint

from chb.figlib import FULL, figure
from chb.figlib.physics import Frame


@figure("s14-12-overlap-of-kinds", size=(FULL, 2.2), kind="graph",
        alt="Four horizontal bars over a temperature axis. Molecules reach from minus 210 to 186 degrees, ions from 338 to 2852, metals from minus 39 to 3410, giant ones from "
            "1410 to 3642. A dashed line at 801 degrees cuts two bars, ions and metals. A dashed line at 2000 cuts three.")
def overlap(c):
    page(c, FULL, 2.2)
    f = Frame(c, (-300, 4000), (-0.6, 3.5), box=(3.75, 0.75, 12.2, 4.85))
    f.axes(r"t", "", "°C", xticks=[0, 1000, 2000, 3000, 4000], xticklabels=["0", "1{,}000", "2{,}000", "3{,}000", "4{,}000"], yticks=[], over=(0.3, 0))
    rows = thirty()
    for k, kind in enumerate(KINDS):
        ts = [r["first_C"] for r in rows if r["kind"] == kind]
        a, b = f(min(ts), 3 - k), f(max(ts), 3 - k)
        c.rounded_rect(a[0], a[1] - 0.22, b[0], b[1] + 0.22, 0.05, color=COLOUR[kind], width=1.0, fill=tint(COLOUR[kind], 0.75))
        for t in ts:
            c.circle(f(t, 3 - k), 0.05, color=COLOUR[kind], fill=COLOUR[kind], width=0.3)
        badge(c, 0.45, a[1], kind)
        c.text((0.85, a[1]), r"\strut " + NAME[kind], pos="right", gap=1)
    for t in (801, 2000):
        c.path([f(t, -0.6), f(t, 3.5)], color=MARK, width=1.1, dash="dashed")
    c.label(f(801, 3.5), "801", pos="above", color=MARK, gap=2)
    c.label(f(2000, 3.5), "2{,}000", pos="above", color=MARK, gap=2)
