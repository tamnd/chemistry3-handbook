"""E3, Chapter 9, fig:nos-what-can-fly. The vapour pressure of thirteen substances of foods against their molar mass."""

from _e3_09 import (
    FULL,
    GREY,
    SMELL,
    SUGAR,
    dot,
    figure,
    graph,
    math,
    page,
    powers,
    table,
    words,
)

PASCAL = 133.322                                                  # pascals in one millimetre of mercury
LIFT = {"linalool": 0.12, "menthol": -0.04, "ethyl acetate": 0.08, "diacetyl": -0.1}
SIDE = {"diacetyl": "left", "ethyl acetate": "right", "hexanal": "left", "furfuryl alcohol": "left", "guaiacol": "left", "cinnamaldehyde": "left"}


@figure("e3-09-what-can-fly", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Thirteen filled points. To the right the molar mass from 86 to 194 grams per mole, upwards the vapour pressure on a scale of "
            "powers of ten. Ethyl acetate and diacetyl are near ten thousand pascals, vanillin near 0.02 and caffeine near 0.0001.")
def fly(c):
    page(c, FULL, 3.3)
    ticks, names = powers(-4, 5)
    f = graph(c, (56, 212), (-4.3, 5), (1.5, 1.25, 13.1, 7.7), [60, 80, 100, 120, 140, 160, 180, 200], ticks, "molar mass in g/mol", "vapour pressure at 25 °C in Pa", yl=names)
    rows = table("vapour-pressure")
    assert len(rows) == 13
    values = [r["vapour_pressure_mmHg"] * PASCAL for r in rows]
    assert 7.5 < math.log10(max(values) / min(values)) < 8.5
    for r, v in zip(rows, values, strict=True):
        x, y = f.P((r["molar_mass"], math.log10(v)))
        color = SUGAR if r["name"] == "caffeine" else SMELL
        dot(c, (x, y), "full", color, 0.1)
        side = SIDE.get(r["name"], "right")
        words(c, x + (0.2 if side == "right" else -0.2), y + LIFT.get(r["name"], 0.0), r["name"], side, color if color == SUGAR else GREY)
