"""P2, Chapter 5, fig:far-haber-loop. The loop of the ammonia synthesis: catalyst, cooler, separator, pump."""

from chb.figlib import FULL, figure

HOT, COLD, STEEL = "#C2681C", "#2B6CB0", "#E3E7EC"


@figure("p2-05-haber-loop", size=(FULL, 2.7), kind="drawing",
        alt="A loop of four stations. Fresh nitrogen and hydrogen enter from the left into a pump. The pump sends the gas to a hot "
            "steel vessel with the catalyst. From there gas with some ammonia goes to a cooler. In a vessel below, liquid ammonia "
            "collects and is drawn off. The rest of the gas goes back to the pump.")
def haber_loop(c):
    def box(x, y, w, h, fill, lines):
        c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True,
               color="ink", width=1.0, fill=fill)
        for i, s in enumerate(lines):
            c.text((x, y + 0.21 * (len(lines) - 1) - 0.42 * i), s, pos="center", gap=0)

    box(0, 0, 1.9, 1.1, STEEL, ("pump", "200 bar"))
    box(3.4, 2.6, 2.5, 1.3, "#F7DFC8", ("catalyst", "hot"))
    box(7.4, 2.6, 2.1, 1.3, "#D7E6F5", ("cooler",))
    box(7.4, 0, 2.1, 1.4, "#D7E6F5", ("ammonia turns", "liquid"))
    c.path([(0, 0.55), (0, 2.6)], width=1.4)
    c.arrow((0, 2.6), (2.13, 2.6), width=1.4)
    c.arrow((4.67, 2.6), (6.33, 2.6), width=1.4, color=HOT)
    c.arrow((7.4, 1.93), (7.4, 0.73), width=1.4, color=COLD)
    c.arrow((6.33, 0), (0.98, 0), width=1.4)
    c.arrow((-2.7, 0), (-0.98, 0), width=1.4)
    c.arrow((8.47, -0.35), (10.0, -0.35), width=1.4, color=COLD)
    c.label((-2.75, 0.02), r"\mathrm{N_2 + 3\,H_2}", pos="above right", gap=6)
    c.label((9.95, -0.33), r"\mathrm{NH_3(l)}", pos="above left", gap=4, color=COLD)
    c.text((5.5, 2.62), "some", pos="above", gap=16, color=HOT)
    c.label((5.5, 2.62), r"\mathrm{NH_3}", pos="above", gap=4, color=HOT)
    c.text((3.65, 0), "the rest goes round again", pos="above", gap=4)
