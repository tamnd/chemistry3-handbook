"""P5, Chapter 14, fig:unk-library. Five gases that are not in the library, and the name that the library gives to each of them."""

from _p5_14 import BANDS, FULL, WRONG, coarse, figure, page, ranking, says, table

H = 2.15
NAMES = {"CO": "carbon monoxide", "CO2": "carbon dioxide", "N2O": "nitrous oxide", "CH4": "methane", "H2O": "water", "NH3": "ammonia", "HCl": "hydrogen chloride", "HBr": "hydrogen bromide", "C2H2": "acetylene"}


def best(gas):
    s, name = ranking(coarse(gas), [g for g in BANDS if g != gas])[0]
    return NAMES[gas], NAMES[name], f"{s:.2f}"


ROWS = [best(g) for g in ("HCl", "CO", "NH3", "C2H2", "HBr")]
assert [r[2] for r in ROWS] == ["0.42", "0.23", "0.14", "0.01", "0.01"], ROWS


@figure("p5-14-library-always-answers", size=(FULL, H), kind="drawing",
        alt="A table with three columns: the gas in the tube, the best name of a library that does not have this gas, and the match number. Hydrogen chloride is called methane with 0.42, carbon monoxide is called nitrous oxide with 0.23, ammonia is called water with 0.14, acetylene is called carbon dioxide with 0.01, hydrogen bromide is called carbon dioxide with 0.01.")
def draw(c):
    page(c, FULL, H)
    table(c, (0.4, 5.0, 10.0), 4.95, ("in the tube", "first name on the list", "match number"), ROWS, step=0.7)
    says(c, 13.3, 0.25, "calculated with our small library of nine gases")
