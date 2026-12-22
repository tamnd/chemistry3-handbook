"""F4, Chapter 1, fig:nam-planets. Seven bodies of the sky, seven metals, and a name of 1787 for five of them."""

from _f4_names import COUNT, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"
SEVEN = (("Sun", "gold", "Au", None), ("Moon", "silver", "Ag", "cristaux de lune"), ("Mercury", "mercury", "Hg", None),
         ("Venus", "copper", "Cu", "cristaux de Vénus"), ("Mars", "iron", "Fe", "safran de mars"),
         ("Jupiter", "tin", "Sn", "sel de jupiter"), ("Saturn", "lead", "Pb", "sucre de saturne"))


@figure("f4-01-planet-metals", size=(FULL, 2.1), aspect="auto", kind="map",
        alt="Seven columns, from the sky to the metal. Sun, gold. Moon, silver, cristaux de lune. Mercury, mercury. Venus, copper, "
            "cristaux de Venus. Mars, iron, safran de mars. Jupiter, tin, sel de jupiter. Saturn, lead, sucre de saturne.")
def planet_metals(c):
    page(c, FULL, 2.1)
    for k, (planet, metal, symbol, old) in enumerate(SEVEN):
        x = 0.96 + 1.92 * k
        c.rounded_rect(x - 0.86, 4.35, x + 0.86, 5.05, 0.08, fill=tint(COUNT, 0.86), color=COUNT, width=0.8)
        c.text((x, 4.7), STRUT + planet)
        c.arrow((x, 4.25), (x, 3.6), color="muted")
        el.atom(c, (x, 3.05), symbol, r=0.45, show="symbol")
        c.text((x, 2.25), STRUT + metal)
        if old:
            first, last = old.rsplit(" de ", 1)
            c.text((x, 1.2), STRUT + r"\textit{" + first + "}", color="mutedtext")
            c.text((x, 0.72), STRUT + r"\textit{de " + last + "}", color="mutedtext")
    c.segment((0.1, 1.72), (13.36, 1.72), color="muted", width=0.6)
