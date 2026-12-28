"""M3, How to use this book, fig:m3-read-a-map. A property map in four steps."""

from _m3_00 import CERAMIC, FULL, LINE, METAL, WRONG, figure, page, words
from _propmap import SOLID, field, guide, paper, solids

H = 3.0
METALS = ("St", "Al", "Ti", "Mg")
STEPS = (("One step on the paper", "is a factor of ten."), ("A dot is one solid.", "Al: 2.71 and 68.3"), ("A pale field is", "a family."), ("On the line all poles", "weigh the same. Above", "it they are lighter."))


@figure("m3-00-read-a-map", size=(FULL, H), aspect="auto", kind="map",
        alt="A map with density from 0.1 to 20 g/cm³ to the right and modulus from 1 to 1000 GPa upwards, both with powers of ten. Dots stand for steel, titanium, aluminium, magnesium, pine and carbon fibre in resin. "
            "A pale field holds the metals. A line with the slope 2 goes through aluminium; pine and carbon fibre lie above it. Four numbers mark what to read: the axis, a dot, the field and the line.")
def draw(c):
    page(c, FULL, H)
    at = paper(c, (1.35, 1.35, 8.6, 6.5), (0.1, 20), (1, 1000), "density in g/cm³", "modulus in GPa")
    field(c, at, METALS, METAL)
    guide(c, at, 2, (SOLID["Al"]["rho"], SOLID["Al"]["E"]), width=1.8)
    solids(c, at, (*METALS, "Pi", "CF"), {"Al": "right", "Mg": "left", "Pi": "left", "CF": "above", "St": "right", "Ti": "right"})
    x, y = at(SOLID["Al"]["rho"], SOLID["Al"]["E"])
    a, b = at(10, 1)[0], at(1, 1)[0]
    c.path([(b, 1.62), (a, 1.62)], color=CERAMIC, width=1.6, arrow="<->")
    spots = ((CERAMIC, (a + b) / 2, 1.95), (METAL, x - 0.33, y + 0.02), (METAL, *at(5.1, 215)), (WRONG, *at(0.62, 6.9)))
    v = 6.35
    for k, ((ink, u, w), lines) in enumerate(zip(spots, STEPS, strict=True)):
        for p in ((u, w), (9.35, v)):
            c.circle(p, 0.19, fill=ink, color="white", width=0.8)
            c.text(p, rf"\textbf{{{k + 1}}}", size="tiny", color="white", gap=0)
        words(c, 9.7, v - 0.2 * (len(lines) - 1), lines, pos="right", colour=LINE)
        v -= 0.4 * len(lines) + 0.62
