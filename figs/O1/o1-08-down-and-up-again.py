"""O1, Chapter 8, fig:sub-down-up. The four bromides of the page of 1940: the stream with the base falls, the stream without it rises at the end."""

import math

from _o1_08 import CENTRE, IN, page, table, tint, words

from chb.figlib import FULL, figure

ROWS = [(r["bromide"], float(r["k1_1e-5_per_s"]), float(r["k2_1e-5_l_per_mol_s"] or 0), float(r["k1_with_1_mol_per_l_1e-5_per_s"])) for r in table("rates-1940", "bromides")]
for _, k, k2, total in ROWS:
    assert abs((k + k2) / total - 1) < 0.002
HALF = [math.log(2) / (1e-5 * r[3]) for r in ROWS]
SAY = ("32 s", "6.8 min", "3.9 h", "69 s")
assert [round(HALF[0]), round(HALF[1] / 60, 1), round(HALF[2] / 3600, 1), round(HALF[3])] == [32, 6.8, 3.9, 69]


@figure("o1-08-down-and-up-again", size=(FULL, 3.1), kind="graph",
        alt="Four groups of two bars on an axis with powers of ten. The bars with the base, at 1 mol/L, fall from 2140 through 171 to 4.75, and there is none for 2-bromo-2-methylpropane. "
            "The bars without the base are 0.349, 0.139, 0.237 and then 1010. The half-lives over the groups are 32 seconds, 6.8 minutes, 3.9 hours and 69 seconds.")
def down_and_up_again(c):
    page(c, FULL, 3.1)
    x0, x1, y0, y1 = 1.7, 13.1, 1.35, 6.2
    Y = lambda k: y0 + (y1 - y0) * (math.log10(k) + 1.2) / 4.7
    for n in range(-1, 4):
        c.segment((x0, Y(10.0 ** n)), (x1, Y(10.0 ** n)), color=tint("ink", 0.85), width=0.6)
        c.text((x0 - 0.15, Y(10.0 ** n)), ("$%d$" % 10 ** n) if n >= 0 else "$0.1$", pos="left")
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    names = (("bromomethane", ""), ("bromoethane", ""), ("2-bromopropane", ""), ("2-bromo-2-", "methylpropane"))
    tops = []
    for i, ((_, k, k2, total), (a, b), say) in enumerate(zip(ROWS, names, SAY, strict=True)):
        x = 3.0 + 2.85 * i
        for m, v, colour in ((x - 0.42, k2, IN), (x + 0.42, k, CENTRE)):
            if v:
                c.polygon([(m - 0.33, y0), (m + 0.33, y0), (m + 0.33, Y(v)), (m - 0.33, Y(v))], fill=tint(colour, 0.2), color=None)
                c.text((m, Y(v) + 0.25), "$%g$" % v, color=colour)
            else:
                words(c, m, y0 + 0.25, "none", colour)
        words(c, x, 0.95, a)
        words(c, x, 0.5, b)
        words(c, x, y1 + 0.75, say)
        tops.append((x, Y(total) + 0.55))
    words(c, 0.1, y1 + 0.75, "half-life", "mutedtext", "right")
    words(c, 0.1, y1 + 0.2, r"$10^{-5}$ 1/s", "mutedtext", "right")
    words(c, 8.7, 5.35, "with the base", IN, "center")
    words(c, 8.7, 4.85, "without the base", CENTRE, "center")
