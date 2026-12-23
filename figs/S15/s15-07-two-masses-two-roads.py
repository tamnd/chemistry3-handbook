"""S15, Chapter 7, fig:run-two-masses-two-roads. From two masses to the moles, one question in the middle, and one road on."""

from _s15 import COUNTS, GREY, MARK, box, link, page
from _s15_07 import MASS, run

from chb.figlib import FULL, figure

HAVE = {"H2": 4.00 / MASS["H2"], "O2": 16.0 / MASS["O2"]}
FIRST, MADE, LEFT, _ = run({"H2": 2, "O2": 1}, {"H2O": 2}, HAVE)
assert FIRST == "O2" and f"{HAVE['H2']:.2f} {HAVE['O2']:.3f} {MADE['H2O']:.2f} {MADE['H2O'] * MASS['H2O']:.1f}" == "1.98 0.500 1.00 18.0"


@figure("s15-07-two-masses-two-roads", size=(FULL, 2.45), kind="map",
        alt="A map. Above left 4.00 g of H2, above right 16.0 g of O2. An arrow from each goes down to its moles: 1.98 mol and 0.500 mol. Both point to a box in the middle: what runs out? "
            "From there one arrow goes down to 1.00 mol of H2O and on to 18.0 g.")
def f(c):
    page(c, FULL, 2.45)
    a = box(c, 1.9, 5.5, 3.2, 0.8, r"4.00 g of H$_2$")
    b = box(c, 11.55, 5.5, 3.2, 0.8, r"16.0 g of O$_2$")
    p = box(c, 1.9, 3.1, 3.2, 0.8, r"1.98 mol of H$_2$")
    q = box(c, 11.55, 3.1, 3.2, 0.8, r"0.500 mol of O$_2$")
    m = box(c, 6.73, 3.1, 3.3, 1.2, ["Which one", "runs out?"], colour=COUNTS, strong=True)
    r = box(c, 6.73, 0.7, 3.4, 0.8, r"1.00 mol of H$_2$O", colour=MARK)
    s = box(c, 11.55, 0.7, 3.2, 0.8, r"18.0 g of H$_2$O", colour=GREY)
    link(c, a, p, r"$\div\ M$", 1)
    link(c, b, q, r"$\div\ M$", -1)
    link(c, p, m)
    link(c, q, m)
    link(c, m, r, "across", 1)
    link(c, r, s, r"$\times\ M$", 1)
