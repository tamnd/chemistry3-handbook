"""O1, Chapter 2, fig:drw-iodine. The account behind the iodine number of triolein."""

from _o1_02 import KINDS, STRUT, box, link, page
from chb.figlib import FULL, figure

H = 1.75
C, HY, O, I = 12.011, 1.008, 15.999, 126.904
TRIOLEIN = 57 * C + 104 * HY + 6 * O
IODINE = 3 * 2 * I


@figure("o1-02-iodine-count", size=(FULL, H), aspect="auto", kind="drawing",
        alt="An account in four boxes. One molecule of triolein has three double bonds. Three molecules of iodine go to them. In grams: 885.5 of "
            "triolein and 761.4 of iodine. So 100 grams of triolein take up 86.0 grams.")
def iodine_count(c):
    page(c, FULL, H)
    assert f"{TRIOLEIN:.1f}" == "885.5" and f"{IODINE:.1f}" == "761.4" and f"{100 * IODINE / TRIOLEIN:.1f}" == "86.0"
    grey, red = KINDS["double"].colour, "#7C3AED"
    a = box(c, 2.0, 3.3, 3.5, 1.3, ["1 triolein", "3 double bonds"], grey)
    b = box(c, 2.0, 1.0, 3.5, 1.3, ["3 iodine molecules", "one for each"], red)
    d = box(c, 7.0, 3.3, 3.0, 1.0, "885.5 g", grey)
    e = box(c, 7.0, 1.0, 3.0, 1.0, "761.4 g", red)
    f = box(c, 11.5, 2.15, 3.3, 1.5, ["for 100 g of oil", r"\textbf{86.0 g of iodine}"], red, strong=True)
    link(c, a, d, "1 mol")
    link(c, b, e, "3 mol")
    link(c, d, f)
    link(c, e, f)
    assert STRUT
