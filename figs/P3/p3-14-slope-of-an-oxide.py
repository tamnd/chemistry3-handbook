"""P3, Chapter 14, fig:cou-slope-of-an-oxide. The entropy before and after, and the line that rises because of it."""

from _p3_14 import COLOUR, FULL, OXYGEN, draw_line, figure, gibbs, page, pl, tint, words

H = 3.1
S_ZN, S_O2, S_ZNO = 2 * 41.63, 205.15, 2 * 43.20
assert round(S_ZNO - S_ZN - S_O2, 1) == -202.0


@figure("p3-14-slope-of-an-oxide", size=(FULL, H), kind="graph",
        alt="Left: two columns of entropy at 298 K. Before the reaction 83 joules per kelvin for two moles of zinc and 205 for one mole of oxygen; after it 86 for two moles of zinc oxide. The loss is 202. Right: the line "
            "of zinc oxide from 298 to 1000 K rises from minus 641 to minus 495 kilojoules, by 0.202 for each kelvin at its left end.")
def slope(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0, 300), box=(1.25, 0.95, 5.0, 6.7))
    f.axes("", "S^\\circ", "", "J/K", xticks=(), yticks=(0, 100, 200, 300), over=(0.2, 0.3))
    zinc = COLOUR["ZnO"]

    def column(x, a, b, colour, rows):
        c.path([tuple(f(x, a)), tuple(f(x + 0.32, a)), tuple(f(x + 0.32, b)), tuple(f(x, b))], closed=True, color=colour, fill=tint(colour, 0.65), width=0.9)
        words(c, f(x + 0.16, (a + b) / 2), rows, size="footnotesize", gap=0.38)

    column(0.1, 0, S_ZN, "#6B7280", [r"$\ce{2Zn}$", f"${S_ZN:.0f}$"])
    column(0.1, S_ZN, S_ZN + S_O2, OXYGEN, [r"$\ce{O2}$", f"${S_O2:.0f}$"])
    column(0.6, 0, S_ZNO, zinc, [r"$\ce{2ZnO}$", f"${S_ZNO:.0f}$"])
    c.arrow(tuple(f(0.76, S_ZN + S_O2)), tuple(f(0.76, S_ZNO + 3)), color="ink", width=1.4)
    c.segment(f(0.43, S_ZN + S_O2), f(0.95, S_ZN + S_O2), color="muted", width=0.7, dash="dotted")
    words(c, f(0.79, 190), ["lost:", "$202$"], pos="right")
    words(c, f(0.26, -18), "before")
    words(c, f(0.76, -18), "after")
    g = pl.Frame(c, (200, 1000), (-700, -450), box=(7.6, 0.95, 12.3, 6.7))
    g.axes("T", r"\Delta G^\circ", "K", "kJ/mol", xticks=(200, 400, 600, 800, 1000), yticks=(-700, -650, -600, -550, -500, -450), over=0.25)
    draw_line(c, g, "ZnO", t1=1000, width=2.0)
    a, b = (400, gibbs("ZnO", 400)), (800, gibbs("ZnO", 400) + 400 * 0.2020)
    c.path([tuple(g(*a)), tuple(g(800, a[1])), tuple(g(*b))], color="ink", width=0.9)
    words(c, g(600, a[1] - 12), "$400$ K", size="footnotesize")
    words(c, g(812, (a[1] + b[1]) / 2), "$+81$ kJ", pos="right", size="footnotesize")
    words(c, g(230, -482), ["slope $= 0.202$ kJ/K", r"$= -\Delta S^\circ$"], pos="right", colour=zinc)
