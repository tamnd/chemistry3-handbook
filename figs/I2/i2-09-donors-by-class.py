"""I2, Chapter 9, fig:hsb-donors. The donor atoms of three groups, the hard one at the top."""

from _i2_09 import HARD, MIDDLE, SOFT, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib.ptable import cell

HUES = {"N": HARD, "O": HARD, "F": HARD, "P": SOFT, "S": SOFT, "Cl": MIDDLE, "Br": MIDDLE, "I": SOFT}
WORDS = {"N": "hard", "O": "hard", "F": "hard", "P": "soft", "S": "soft", "Cl": "middle", "Br": "middle", "I": "soft"}


@figure("i2-09-donors-by-class", size=(FULL, 1.8), aspect="auto", kind="periodic-table",
        alt="A piece of the periodic table with groups 15, 16 and 17. Nitrogen, oxygen and fluorine are hard. Chlorine and bromine are in the middle. Phosphorus, sulfur and "
            "iodine are soft. An arrow downwards says softer. On the right stand examples: water, ammonia and fluoride, chloride and bromide, and the sulfur in egg and iodide.")
def donors(c):
    page(c, FULL, 1.8)
    w, h = 1.25, 0.92
    for s, hue in HUES.items():
        g, p = cell(s)
        x, y = 1.9 + w * (g - 15), 0.2 + h * (5 + p)
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(hue, 0.78), color="muted", width=0.6)
        c.label((x + w / 2, y + 0.64 * h), rf"\mathrm{{{s}}}", pos="center", gap=0)
        c.text((x + w / 2, y + 0.24 * h), STRUT + WORDS[s], gap=0, color=hue, size="footnotesize", tick=True)
    for g in (15, 16, 17):
        c.text((1.9 + w * (g - 14.5), 4.15), str(g), gap=0, color="mutedtext")
    c.arrow((1.45, 3.7), (1.45, 0.4), width=1.3)
    c.text((1.3, 2.05), STRUT + "softer", pos="left", gap=0)
    for y, head, say, hue in ((3.4, "hard", "water, ammonia, fluoride", HARD), (2.0, "middle", "chloride, bromide", MIDDLE), (0.65, "soft", "sulfur in an egg, iodide", SOFT)):
        c.text((6.4, y + 0.22), STRUT + r"\textbf{" + head + "}", pos="right", gap=0, color=hue)
        c.text((6.4, y - 0.22), STRUT + say, pos="right", gap=0)
