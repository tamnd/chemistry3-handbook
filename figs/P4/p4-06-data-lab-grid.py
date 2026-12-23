"""P4, Chapter 6, fig:nev-data-lab-grid. The nine sets with their exact constants, and empty columns."""

from _p4_06 import FULL, NINE, UNDER, exact, page, tint, HIDDEN

from chb.figlib import figure

EXACT = ("0.00486", "0.980", "0.247", "0.292", "3.94", "3.06", "0.456", "4.38", "0.0299")
assert all(abs(float(s) / exact(*m) - 1) < 0.002 for s, m in zip(EXACT, NINE, strict=True))
XS = (0.55, 1.85, 3.25, 4.65, 6.4, 8.35, 10.1, 11.95)
HEADS = ("\\text{set}", "k_1", "k_{-1}", "k_2", "\\text{exact } k", "\\text{steady}", "\\text{short}", "\\text{good to 5 \\%?}")


@figure("p4-06-data-lab-grid", size=(FULL, 2.8), kind="map",
        alt="A table with nine rows. Set, k1, k minus 1, k2 and the exact constant: 0.2, 40, 1, 0.00486; 1, 1, 50, 0.980; 0.5, 10, 10, 0.247; 10, 90, 3, 0.292; 4, 0.5, 40, 3.94; 8, "
            "8, 8, 3.06; 30, 100, 2, 0.456; 6, 0.6, 6, 4.38; 0.05, 2, 3, 0.0299. Three more columns are empty: steady, short, and good to 5 percent.")
def grid(c):
    page(c, FULL, 2.8)
    top, step = 6.7, 0.63
    for x, h in zip(XS, HEADS, strict=True):
        c.label((x, top), h, pos="center")
    c.segment((0.1, top - 0.32), (13.3, top - 0.32), width=0.9)
    c.path([(5.5, 0.35), (7.35, 0.35), (7.35, top + 0.3), (5.5, top + 0.3)], closed=True, color=None, fill=tint(HIDDEN, 0.88), layer=UNDER)
    for i, m in enumerate(NINE):
        y = top - 0.65 - step * i
        for x, words in zip(XS, (str(i + 1), *(f"{v:g}" for v in m), EXACT[i]), strict=False):
            c.label((x, y), words, pos="center")
        c.segment((0.1, y - step / 2), (13.3, y - step / 2), color="light", width=0.6)
    for x in (7.45, 9.25, 10.95):
        c.segment((x, 0.35), (x, top + 0.3), color="light", width=0.6)
