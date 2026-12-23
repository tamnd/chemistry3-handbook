"""A1, Chapter 2, fig:sep-two-units. 100 g of a fresh leaf and its 18 g of dry matter, with the same 3.0 mg of iron."""

from _a1_02 import ANALYTE, STRUT, TITRANT, box, go, lines, page, tint

from chb.figlib import FULL, figure

H = 2.35
WATER_SHARE, IRON = 0.82, 3.0
DRY = 100 * (1 - WATER_SHARE)
assert abs(DRY - 18) < 1e-9 and round(IRON * 100 / DRY, 1) == 16.7
LEAF = "#7FB069"


@figure("a1-02-leaf-in-two-units", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two columns. The left one is 100 grams of fresh leaf: 82 grams of water and 18 grams of dry matter with 3.0 milligrams of iron. The right one is only the 18 "
            "grams of dry matter, with the same 3.0 milligrams. Beside the left: 3.0 milligrams in 100 grams as received. Beside the right: 16.7 milligrams in 100 grams dry.")
def leaf(c):
    page(c, FULL, H)
    k, y = 0.047, 0.65
    box(c, 3.6, y, 5.6, y + 18 * k, fill=tint(LEAF, 0.25), color="#3F6B2E", width=1.1)
    box(c, 3.6, y + 18 * k, 5.6, y + 100 * k, fill="#DCEBFA", color="#5B86B8", width=1.1)
    box(c, 7.9, y, 9.9, y + 18 * k, fill=tint(LEAF, 0.25), color="#3F6B2E", width=1.1)
    c.polygon([(7.9, y + 18 * k), (9.9, y + 18 * k), (9.9, y + 100 * k), (7.9, y + 100 * k)], fill=None, color="muted", width=0.7, dash="dashed")
    for x in (3.6, 7.9):
        for u, v in ((0.35, 0.25), (1.0, 0.55), (1.6, 0.3)):
            c.circle((x + u, y + v), 0.13, n=24, fill=ANALYTE, color="white", width=0.6)
    c.text((4.6, y + 59 * k), STRUT + "82 g water")
    c.text((8.9, y + 59 * k), STRUT + "gone", color="mutedtext")
    lines(c, 3.4, y + 9 * k, ("18 g dry matter", "with 3.0 mg iron"), pos="left")
    lines(c, 3.4, y + 80 * k, ("100 g", "fresh leaf"), pos="left")
    go(c, (5.85, y + 9 * k), (7.65, y + 9 * k))
    c.text((6.75, y + 9 * k + 0.35), STRUT + "oven", color="mutedtext")
    lines(c, 10.1, y + 9 * k, ("18 g dry matter", "with 3.0 mg iron"), pos="right")
    c.text((4.6, 0.25), STRUT + "\\textbf{3.0 mg} in 100 g, as received", color=TITRANT)
    c.text((9.6, 0.25), STRUT + "\\textbf{16.7 mg} in 100 g, dry mass", color=TITRANT)
