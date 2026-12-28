"""T3, Chapter 7, fig:cgr-error-plant-means-nothing-added. What one kilogram of polyethylene from cane has put into the air on its way, step by step."""

from _t3 import FILL, GONE, STRUT, page, says, tint, words
from _t3_03 import Paper

from chb.figlib import FULL, figure


@figure("t3-07-error-plant-means-nothing-added", size=(FULL, 3.1), kind="graph",
        alt="Five bars, each begins where the one above ends. Field 0.5, nitrous oxide from the field 0.4, mill and lorry 0.3, "
            "joining to a chain 1.0, ship 0.2. Together 2.4 kilograms of carbon dioxide equivalent.")
def views(c):
    page(c, FULL, 3.1)
    rows = [("tractor, fertiliser plant", 0.5), ("N₂O from the field", 0.4), ("mill and lorry", 0.3), ("from sugar to chain", 1.0), ("ship", 0.2)]
    f = Paper(c, (4.9, 12.7), (1.7, 7.1), (0, 2.5), (0, 6))
    f.bottom([0, 0.5, 1, 1.5, 2, 2.5], "kg of CO₂ equivalent for 1 kg of plastic", grid=True)
    at = 0
    for i, (name, v) in enumerate(rows):
        y = 5.5 - i
        a, b = f.at(at, y - 0.3), f.at(at + v, y + 0.3)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GONE, 0.5), color=GONE, width=0.9, layer=FILL)
        words(c, 4.7, (a[1] + b[1]) / 2, name, pos="left")
        words(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, f"{v}", size="small")
        at += v
        c.segment((b[0], a[1]), (b[0], a[1] - 0.36), color=GONE, width=0.7)
    assert abs(at - 2.4) < 1e-9
    words(c, 4.7, f.at(0, 0.5)[1], "together", pos="left")
    a, b = f.at(0, 0.2), f.at(at, 0.8)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GONE, 0.2), color=GONE, width=0.9, layer=FILL)
    c.text(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), STRUT + "2.4", color="white", size="small")
    says(c, 13.2, 0.4, "our round numbers")
