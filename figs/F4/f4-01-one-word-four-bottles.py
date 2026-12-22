"""F4, Chapter 1, fig:nam-one-word. The word soda and the four things that it can mean."""

from _f4_names import COUNT, MARK, MINUS, STRUT, card, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ROWS = (("baking soda", ch.tex("NaHCO3", ""), "for cakes", MARK), ("washing soda", ch.tex("Na2CO3", ""), "for clothes; irritates the eyes", COUNT),
        ("caustic soda", ch.tex("NaOH", ""), "danger: burns skin and eyes", MINUS), ("soda water", r"\mathrm{CO_2}\ \text{in water}", "to drink", None))


@figure("f4-01-one-word-four-bottles", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="The word soda with four arrows. Baking soda, NaHCO3, for cakes. Washing soda, Na2CO3, for clothes, irritates the "
            "eyes. Caustic soda, NaOH, danger: burns skin and eyes. Soda water, carbon dioxide in water, to drink.")
def one_word_four_bottles(c):
    page(c, FULL, 2.2)
    card(c, 1.15, 2.8, "``soda''", 1.8, h=0.75)
    for k, (name, formula, use, colour) in enumerate(ROWS):
        y = 4.85 - 1.37 * k
        c.arrow((2.15, 2.8 + 0.16 * (1.5 - k)), (3.55, y), color=colour or "muted")
        card(c, 4.9, y, name, 2.5, colour=colour)
        c.label((7.45, y), formula, pos="center")
        c.text((8.75, y), STRUT + use, pos="right", gap=0, color=MINUS if k == 2 else "mutedtext")
