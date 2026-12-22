"""P1, Chapter 13, fig:gas-density-of-gases. The density of eight gases at 25 degrees Celsius and 1 bar, by the law."""

from _p1_13 import AIR, MARK, MERCURY, tint
from _p1_13_law import R

from chb.figlib import figure
from chb.figlib import physics as ph

MASS = (("hydrogen", r"\mathrm{H_2}", 2.016), ("helium", r"\mathrm{He}", 4.0026), ("methane", r"\mathrm{CH_4}", 16.043),
        ("nitrogen", r"\mathrm{N_2}", 28.014), ("oxygen", r"\mathrm{O_2}", 31.998), ("argon", r"\mathrm{Ar}", 39.95),
        ("carbon dioxide", r"\mathrm{CO_2}", 44.009), ("butane", r"\mathrm{C_4H_{10}}", 58.124))
AIR_MASS = 0.78084 * 28.014 + 0.209476 * 31.998 + 0.00934 * 39.95 + 0.000314 * 44.009
assert round(AIR_MASS, 2) == 28.96


def grams(M):
    """g/L at 100 kPa and 298.15 K"""
    return 100 * M / (R * 298.15)


assert round(grams(AIR_MASS), 2) == 1.17 and round(grams(4.0026), 2) == 0.16 and round(grams(44.009), 2) == 1.78


@figure("p1-13-density-of-gases", size=(4.6, 2.75), kind="graph",
        alt="Bars for the density of eight gases in grams per litre: hydrogen 0.08, helium 0.16, methane 0.65, nitrogen "
            "1.13, oxygen 1.29, argon 1.61, carbon dioxide 1.78 and butane 2.34. A line marks air at 1.17. The first "
            "four are below the line.")
def density_of_gases(c):
    f = ph.Frame(c, (0, 2.6), (0, 8), box=(0, 0, 18, 11.2))
    f.axes("", "", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[], grid=False, over=(0.4, 0.2))
    for i, (name, tex, M) in enumerate(MASS):
        y, v = 7.5 - i, grams(M)
        light = M < AIR_MASS
        c.polygon(list(f.pts([0, v, v, 0], [y - 0.3, y - 0.3, y + 0.3, y + 0.3])), width=0.8,
                  fill=tint(AIR, 0.6) if light else tint(MERCURY, 0.45))
        c.text((f(0, y)[0] - 0.35, f(0, y)[1]), f"{name} ${tex}$", pos="left")
        c.text((f(v, y)[0] + 0.3, f(v, y)[1]), f"{v:.2f}", pos="right", size="footnotesize")
    a, b = f(grams(AIR_MASS), 0), f(grams(AIR_MASS), 8)
    c.segment((a[0], a[1]), (b[0], b[1] + 0.3), color=MARK, width=1.2, dash="dashed")
    c.text((b[0], b[1] + 0.95), "air 1.17", color=MARK)
    c.text((9, -2.3), "density in g/L")
