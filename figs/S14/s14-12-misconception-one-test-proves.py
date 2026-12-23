"""S14, Chapter 12, fig:des-misconception-one-test-proves. Behind one answer stand two structures."""

from _s14_12 import COLOUR, PAPER, badge, page

from chb.figlib import FULL, figure

CARDS = (("melts below 300 °C", (("molecular", "wax"), ("metallic", "gallium"))), ("dissolves in water", (("molecular", "sugar"), ("ionic", "table salt"))),
         ("conducts when dry", (("metallic", "copper"), ("giant", "graphite"))))


@figure("s14-12-misconception-one-test-proves", size=(FULL, 1.6), kind="map",
        alt="Three cards with one answer each, and two arrows from each card. Melts below 300 degrees: wax, molecules, and gallium, a metal. Dissolves in water: sugar, molecules, and table salt, "
            "ions. Conducts when dry: copper, a metal, and graphite, a giant.")
def proves(c):
    page(c, FULL, 1.6)
    for k, (word, ends) in enumerate(CARDS):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.0, 2.95, x + 2.0, 3.75, 0.1, color="ink", width=1.0, fill=PAPER)
        c.text((x, 3.35), r"\strut " + word, pos="center")
        for s, (kind, name) in zip((-1, 1), ends, strict=True):
            u = x + 1.05 * s
            c.arrow((x + 0.5 * s, 2.92), (u, 1.75), color="ink", width=0.9)
            badge(c, u, 1.42, kind)
            c.text((u, 0.75), r"\strut " + name, pos="center", color=COLOUR[kind])
