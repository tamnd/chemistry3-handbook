"""M2, Chapter 14, fig:flp-problem-forms. Two straight Gibbs lines of an invented solid, to read entropies, heat and temperature from."""

from _m2_14 import COLD, FULL, HOT, figure, page, pl, say


def g(form, t):
    """kJ/mol; the entropies are 30 and 40 J/(mol K) and the heat of the change is 4 kJ/mol."""
    return -0.030 * t if form == "K" else 4 - 0.040 * t


assert abs(g("K", 400) - g("L", 400)) < 1e-9 and (g("K", 200), g("K", 600), g("L", 200), g("L", 600)) == (-6, -18, -4, -20)


@figure("m2-14-problem-two-forms", size=(FULL, 3.1), kind="graph",
        alt="Two falling lines on a sheet with squares, from 200 to 600 kelvin. The line K goes from minus 6 to minus 18 kilojoules per mole, the line L from minus 4 to minus 20.")
def forms(c):
    page(c, FULL, 3.1)
    f = pl.Frame(c, (200, 600), (-22, -2), box=(2.6, 1.4, 11.4, 6.9))
    f.axes(x="", y="", xticks=[200, 300, 400, 500, 600], yticks=[-20, -16, -12, -8, -4], yticklabels=["\N{MINUS SIGN}" + str(k) for k in (20, 16, 12, 8, 4)], grid=False)
    for t in range(200, 601, 50):
        c.segment(f(t, -22), f(t, -2), color="muted", width=0.4)
    for y in range(-22, -1, 2):
        c.segment(f(200, y), f(600, y), color="muted", width=0.4)
    for name, ink in (("K", COLD), ("L", HOT)):
        c.path([f(200, g(name, 200)), f(600, g(name, 600))], color=ink, width=2.2)
        say(c, 11.65, f(0, g(name, 600))[1], name, pos="right", color=ink)
    say(c, 2.2, 7.35, "Gibbs energy in kJ/mol", pos="right")
    say(c, 7.0, 0.45, "temperature in K")
