"""M1, Chapter 3, fig:avg-calibration. The calibration line of Ross and Frolen, with the masses of the eleven known substances."""

from _m1_03 import FRACTIONS, FULL, GREY, MASS, NUM, Graph, bold, count, figure, math, page, rect, say, says

ALKANES = [506, 1320]                                   # 36 and 94 carbon atoms
LIGHT = [int(f["mw_light_g_per_mol"]) for f in FRACTIONS if f["light_used_for_calibration"] == "yes"]
OSMOSIS = [int(f["mn_osmometry_g_per_mol"]) for f in FRACTIONS if f["light_used_for_calibration"] != "yes"]
assert len(ALKANES) + len(LIGHT) + len(OSMOSIS) == 11 and max(LIGHT) == 688_000 and 30.6 < count(688_000) < 31


@figure("m1-03-calibration-curve", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the molar mass on a logarithmic axis against the count, from 30 to 43. The line falls and gets steeper, from about 900,000 grams per mole at count 30 to 500 at count 42.5. On it stand eleven marks: two squares for pure hydrocarbons "
            "at the lower end and nine for fractions of polyethylene.")
def calibration(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.75, 1.05, 13.1, 6.75), (30, 43), (2.4, 6.1))
    for n in (3, 4, 5, 6):
        for k in range(2, 10):
            if n - 1 + math.log10(k) > 2.4:
                g.c.segment((g.r[0] - 0.05, g.y(n - 1 + math.log10(k))), (g.r[0], g.y(n - 1 + math.log10(k))), color=GREY, width=0.6)
    g.frame([(3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1,000,000")], range(30, 44, 2))
    g.names("counts of 5 mL that have left the column", "molar mass in g/mol")
    g.line([(30 + k / 10, 7.4 + 0.106 * (30 + k / 10) - 0.0051 * (30 + k / 10) ** 2) for k in range(127)], "ink", 1.8)
    for m in ALKANES:
        x, y = g.x(count(m)), g.y(math.log10(m))
        rect(c, x - 0.1, y - 0.1, x + 0.1, y + 0.1, "ink", "ink", 0.8)
    for ms, ink in ((LIGHT, MASS), (OSMOSIS, NUM)):
        for m in ms:
            p = (g.x(count(m)), g.y(math.log10(m)))
            if ink == MASS:
                c.polygon([(p[0] - 0.14, p[1]), (p[0], p[1] - 0.14), (p[0] + 0.14, p[1]), (p[0], p[1] + 0.14)], color=ink, fill="white", width=1.5)
            else:
                c.circle(p, 0.1, n=20, color=ink, fill=ink, width=0.8)
    x = 2.2
    for y, ink, words in ((3.35, MASS, "a fraction, mass from light"), (2.75, NUM, "a fraction, mass from the osmotic pressure"), (2.15, "ink", "a pure hydrocarbon, mass from the formula")):
        if ink == MASS:
            c.polygon([(x - 0.14, y), (x, y - 0.14), (x + 0.14, y), (x, y + 0.14)], color=ink, fill="white", width=1.5)
        elif ink == NUM:
            c.circle((x, y), 0.1, n=20, color=ink, fill=ink, width=0.8)
        else:
            rect(c, x - 0.1, y - 0.1, x + 0.1, y + 0.1, ink, ink, 0.8)
        say(c, x + 0.3, y, words, pos="right", color=ink)
    say(c, 8.9, 5.7, bold("long chains first"), pos="right", color=GREY)
    says(c, 13.1, 7.05, "computed from the line of the paper")
