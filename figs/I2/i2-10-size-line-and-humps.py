"""I2, Chapter 10, fig:stb-humps. log beta3 of M(en)3 from Bjerrum 1945, the straight line from manganese to zinc over the number of d electrons
(5 to 10), and the heights above it."""
from _i2 import STRUT, page
from _i2_10 import EN, Frame

from chb.figlib import FULL, figure

H = 2.9
LINE, HUMP = "#64748B", "#7C3AED"
D = {"Mn": 5, "Fe": 6, "Co": 7, "Ni": 8, "Zn": 10}


@figure("i2-10-size-line-and-humps", size=(FULL, H), aspect="auto", kind="graph",
        alt="Points for manganese 5.67, iron 9.52, cobalt 13.82, nickel 18.61 and zinc 12.93. A straight line joins manganese and zinc. Upright bars "
            "show that iron lies 2.4 above it, cobalt 5.2 and nickel 8.6. Copper has no point.")
def humps(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 0.75, 13.0, 6.5, (4.5, 10.5), (0, 20))
    f.axes([5, 6, 7, 8, 9, 10], [0, 5, 10, 15, 20], xl=[rf"\mathrm{{{m}^{{2+}}}}" for m in ("Mn", "Fe", "Co", "Ni", "Cu", "Zn")])
    c.label((1.5, 6.85), r"\log \beta_3", pos="right", gap=0)
    top = {m: sum(EN[m]) for m in D}
    base = lambda d: top["Mn"] + (d - 5) / 5 * (top["Zn"] - top["Mn"])
    c.segment(f.at(5, base(5)), f.at(10, base(10)), color=LINE, width=1.6, dash="dashed")
    for m, d in D.items():
        up = top[m] - base(d)
        if m in ("Fe", "Co", "Ni"):
            assert round(up, 1) == {"Fe": 2.4, "Co": 5.2, "Ni": 8.6}[m]
            c.arrow(f.at(d, base(d)), (f.x(d), f.y(top[m]) - 0.1), color=HUMP, width=2.2)
            c.label((f.x(d) + 0.18, (f.y(base(d)) + f.y(top[m])) / 2), f"+{up:.1f}", pos="right", gap=0, color=HUMP)
        c.circle(f.at(d, top[m]), 0.11, fill="#475569", color="white", width=0.8)
    c.text((f.x(9), f.y(base(9)) - 0.95), STRUT + "smaller and smaller", gap=0, color=LINE)
    c.text((f.x(9), f.low + 0.35), STRUT + "no third en", gap=0, color="mutedtext")
