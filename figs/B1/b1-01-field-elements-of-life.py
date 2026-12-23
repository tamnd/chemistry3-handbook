"""B1, Chapter 1, fig:cel-elements. The periodic table with the six elements of the large molecules in full colour and thirteen more in pale."""

from _b1 import STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib.elements import SYMBOLS, element
from chb.figlib.ptable import cell

COLOURS = "real"
SIX = ("H", "C", "N", "O", "P", "S")
MORE = ("Na", "Mg", "Cl", "K", "Ca", "Mn", "Fe", "Co", "Cu", "Zn", "Se", "Mo", "I")
assert len(MORE) == 13 and not set(SIX) & set(MORE)
S = 0.715                                             # cm for one tile


@figure("b1-01-field-elements-of-life", size=(FULL, 2.75), kind="periodic-table",
        alt="The periodic table with empty tiles. Six tiles have the full colour of their element: hydrogen, carbon, nitrogen, oxygen, phosphorus and sulfur. Thirteen have a pale colour: sodium, magnesium, chlorine, potassium, calcium, manganese, iron, cobalt, copper, zinc, selenium, molybdenum and iodine.")
def f(c):
    page(c, FULL, 2.75)
    for s in SYMBOLS:
        x, y = cell(s)
        x, y, h = S * (x - 0.42), 6.95 + S * (y + 0.5), S / 2 - 0.02
        box = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
        e = element(s)
        if s in SIX:
            c.polygon(box, fill="#" + e.fill, color="ink", width=1.4)
            c.label((x, y), rf"\mathrm{{{s}}}", pos="center", color="#" + e.ink, size="large")
        elif s in MORE:
            c.polygon(box, fill=tint("#6B7280", 0.78), color="muted", width=0.7)
            c.label((x, y), rf"\smash[b]{{\mathrm{{{s}}}}}", pos="center")
        else:
            c.polygon(box, color="light", width=0.4)
    for x, y, fill, words in ((2.55, 6.55, "#43474D", "builds the large molecules"), (2.55, 5.95, tint("#6B7280", 0.78), "also needed, often as an ion")):
        c.polygon([(x - 0.18, y - 0.18), (x + 0.18, y - 0.18), (x + 0.18, y + 0.18), (x - 0.18, y + 0.18)], fill=fill, color="ink", width=0.8)
        c.text((x + 0.25, y), STRUT + words, pos="right", gap=2)
