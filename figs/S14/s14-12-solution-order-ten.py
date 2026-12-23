"""S14, Chapter 12, fig:des-solution-order-ten. The ten on one line. The places come from thirty.csv."""

from _s14_12 import COLOUR, page, tex, thirty

from chb.figlib import FULL, figure
from chb.figlib.physics import Frame

TEN = ("KBr", "W", "SnCl4", "Al", "MgO", "CH4", "C", "Na", "NaF", "Hg")
UP = {"CH4": (1, -170), "Hg": (-1, -190), "SnCl4": (1, 130), "Na": (-1, 130), "Al": (1, -10), "KBr": (-1, 40), "NaF": (1, 60), "MgO": (1, 0), "W": (-1, 0), "C": (1, 0)}


@figure("s14-12-solution-order-ten", size=(FULL, 1.35), kind="graph",
        alt="A temperature line from minus 300 to 4000 degrees Celsius with ten marks. From left to right: methane minus 183, mercury minus 39, tin(IV) chloride minus 33, sodium 98, aluminium "
            "660, potassium bromide 734, sodium fluoride 996, magnesium oxide 2852, tungsten 3410 and graphite 3642.")
def line(c):
    page(c, FULL, 1.35)
    f = Frame(c, (-300, 4000), (0, 1), box=(0.4, 1.7, 12.3, 2.7))
    y = 1.7
    c.arrow((0.4, y), (12.7, y), color="ink", width=0.9)
    c.text((12.75, y), "$t$ (°C)", pos="right", gap=1)
    order = sorted((r for r in thirty() if r["formula"] in TEN), key=lambda r: r["first_C"])
    assert [r["formula"] for r in order] == ["CH4", "Hg", "SnCl4", "Na", "Al", "KBr", "NaF", "MgO", "W", "C"]
    for r in order:
        s, shift = UP[r["formula"]]
        x, u = f(r["first_C"], 0)[0], f(r["first_C"] + shift, 0)[0]
        colour = COLOUR[r["kind"]]
        c.path([(x, y), (x, y + 0.18 * s), (u, y + 0.5 * s)], color=colour, width=0.9)
        c.circle((x, y), 0.08, color="white", fill=colour, width=0.5)
        value = f"{r['first_C']:,.0f}".replace(",", "{,}")
        near, far = (0.75, 1.2) if s > 0 else (0.78, 1.2)
        c.text((u, y + near * s), "$" + tex(r["formula"]) + "$", pos="center", color=colour)
        c.text((u, y + far * s), "$" + value + "$", pos="center", size="footnotesize")
