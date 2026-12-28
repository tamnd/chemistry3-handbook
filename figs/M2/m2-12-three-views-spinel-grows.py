"""Two oxides become spinel, in three views: a white powder, a layer between two grains, one line on paper."""

from _m2_making import *


@figure("m2-12-three-views-spinel-grows", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a small heap of white powder. For the ions: a grain of magnesium oxide and a grain of aluminium oxide with a layer of spinel between them; magnesium ions walk through the layer to the right and aluminium ions to the left. On paper: MgO and Al2O3 give MgAl2O4.")
def views(c):
    page(c, FULL, 2.3)
    for x, t in ((2.0, "for the eye"), (6.7, "for the ions"), (11.4, "on paper")):
        words(c, x, 5.45, t, colour="mutedtext")
    for x in (3.95, 9.45):
        c.segment((x, 0.5), (x, 5.5), color=SOFT, width=0.8)
    c.polygon([(0.4, 1.5), (0.9, 1.9), (1.4, 2.75), (1.95, 3.3), (2.45, 2.85), (3.1, 1.95), (3.6, 1.5)], fill="#F8FAFC", color=GREY, width=1.2)
    rnd = random.Random(5)
    for _ in range(60):
        a, h = rnd.uniform(0.7, 3.3), rnd.random()
        c.circle((a, 1.55 + h * (1.6 - 1.15 * abs(a - 2.0))), 0.035, fill=GREY, color=GREY, width=0.3)
    words(c, 2.0, 0.95, "white, before and after")
    block(c, 4.35, 1.6, 6.0, 4.4, MGO)
    block(c, 6.0, 1.6, 7.4, 4.4, SPI, 0.72)
    block(c, 7.4, 1.6, 9.05, 4.4, ALO)
    c.text((5.1, 4.72), r"$\mathrm{MgO}$")
    c.text((6.7, 4.72), "spinel")
    c.text((8.3, 4.72), r"$\mathrm{Al_2O_3}$")
    for x, y, name, to in ((6.3, 3.75, "Mg2+", 0.75), (7.1, 3.0, "Al3+", -0.75), (6.3, 2.25, "Mg2+", 0.75)):
        ion(c, x, y, name, 0.72)
        c.arrow((x + 0.4 * to, y), (x + 1.25 * to, y), color="ink", width=1.3)
    words(c, 6.7, 0.95, "a layer grows between them")
    c.text((11.4, 3.7), r"$\mathrm{MgO + Al_2O_3}$")
    c.arrow((11.4, 3.3), (11.4, 2.5), color="ink", width=1.4)
    c.text((11.4, 2.05), r"$\mathrm{MgAl_2O_4}$")
    words(c, 11.4, 0.95, "one line")
