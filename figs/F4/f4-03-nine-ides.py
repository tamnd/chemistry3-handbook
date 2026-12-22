"""F4, Chapter 3, fig:sal-nine-ides. Nine negative ions of one atom, in columns by charge."""

from _f4_tags import MARK, MINUS, page, tag

from chb.figlib import FULL, figure
from chb.figlib import elements as el

IDES = {-1: (("H", "hydr"), ("F", "fluor"), ("Cl", "chlor"), ("Br", "brom"), ("I", "iod")),
        -2: (("O", "ox"), ("S", "sulf")), -3: (("N", "nitr"), ("P", "phosph"))}
assert sum(map(len, IDES.values())) == 9


@figure("f4-03-nine-ides", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three columns of ions with their names in two parts. One negative charge: hydr-ide, fluor-ide, "
            "chlor-ide, brom-ide, iod-ide. Two negative charges: ox-ide and sulf-ide. Three negative charges: nitr-ide "
            "and phosph-ide.")
def nine_ides(c):
    page(c, FULL, 2.2)
    for k, (q, ions) in enumerate(IDES.items()):
        x = 0.35 + 4.45 * k
        c.text((x + 2.05, 5.25), ("one charge", "two charges", "three charges")[k])
        c.segment((x, 4.95), (x + 4.0, 4.95), color="muted", width=0.8)
        for i, (sym, front) in enumerate(ions):
            y = 4.15 - 0.9 * i
            c.label((x + 0.45, y + 0.31), el.formula(sym, q), pos="center")
            end = tag(c, x + 1.15, y, front, 1.7, MINUS)
            tag(c, end, y, "ide", 1.05, MARK)
