"""F4, Chapter 3, fig:sal-acid-names. The names of five ions and of their acids, with the endings that change."""

from _f4_tags import COUNT, MARK, MINUS, page, tag

from chb.figlib import FULL, figure
from chb.figlib import elements as el

ROWS = ((("chlor", 1.05, "ide", 0.7, "Cl", -1), ("hydro", 1.1, "chlor", 1.05, "ic", 0.55, r"HCl")),
        (("sulf", 0.8, "ate", 0.7, "SO_4", -2), ("", 0, "sulfur", 1.15, "ic", 0.55, r"H_2SO_4")),
        (("sulf", 0.8, "ite", 0.7, "SO_3", -2), ("", 0, "sulfur", 1.15, "ous", 0.75, r"H_2SO_3")),
        (("nitr", 0.8, "ate", 0.7, "NO_3", -1), ("", 0, "nitr", 0.8, "ic", 0.55, r"HNO_3")),
        (("phosph", 1.3, "ate", 0.7, "PO_4", -3), ("", 0, "phosphor", 1.7, "ic", 0.55, r"H_3PO_4")))
COLOUR = {"ide": MINUS, "ate": MARK, "ite": COUNT}


@figure("f4-03-acid-names", size=(FULL, 1.95), aspect="auto", kind="story",
        alt="Five rows from an ion to its acid. Chloride, one negative charge, gives hydrochloric acid, HCl. Sulfate, two "
            "charges, gives sulfuric acid, H2SO4. Sulfite, two charges, gives sulfurous acid, H2SO3. Nitrate, one charge, "
            "gives nitric acid, HNO3. Phosphate, three charges, gives phosphoric acid, H3PO4. The endings are marked: ide "
            "becomes hydro and ic, ate becomes ic, ite becomes ous.")
def acid_names(c):
    page(c, FULL, 1.95)
    for k, ((stem, w, end, v, sym, q), (front, a, middle, b, last, d, acid)) in enumerate(ROWS):
        assert acid.startswith("H" + (f"_{-q}" if q < -1 else "") + sym.split("_")[0])
        y, colour = 4.1 - 0.97 * k, COLOUR[end]
        c.label((1.0, y + 0.31), el.formula(sym, q), pos="center")
        tag(c, tag(c, 2.2, y, stem, w), y, end, v, colour)
        c.arrow((4.75, y + 0.31), (5.75, y + 0.31), color="muted", width=1.4)
        x = 6.2
        if front:
            x = tag(c, x, y, front, a, colour)
        x = tag(c, tag(c, x, y, middle, b), y, last, d, colour)
        c.text((x + 0.15, y + 0.31), r"\strut acid", pos="right", gap=0)
        c.label((11.9, y + 0.31), rf"\mathrm{{{acid}}}", pos="center")
