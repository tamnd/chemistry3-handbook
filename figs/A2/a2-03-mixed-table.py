"""A2, Chapter 3, fig:twp-mixed-table. The table of two draws with two different bags, chlorine at the top and bromine at the side."""

from _a2_03 import FULL, INK, figure, halogen, halogens, mass, page, square


@figure("a2-03-mixed-table", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A square with four fields. Green balls with 35 and 37 stand at the top, dark balls with 79 and 81 at the left. "
            "The fields have the masses 114, 116, 116 and 118 with the chances 0.3840, 0.1229, 0.3736 and 0.1195. A slanted "
            "line goes through the two fields with 116. On the right are three bars at 114, 116 and 118 with 77, 100 and 24.")
def mixed_table(c):
    page(c, FULL, 2.95)
    square(c, 1.75, 0.4, 2.7, lambda k, x, y: halogen(c, x, y, 0.42, "Cl", k == 1, ("35", "37")[k]), lambda k, x, y: halogen(c, x, y, 0.42, "Br", k == 1, ("79", "81")[k]),
           (("0.3840", "0.1229"), ("0.3736", "0.1195")), (("114", "116"), ("116", "118")), ((0, 1), (1, 0)))
    for p, q in ((0.1, 0.6), (2.05, 3.35), (4.8, 5.95)):
        c.segment((1.75 + p, 0.4 + p), (1.75 + q, 0.4 + q), color=INK, width=1.8)
    c.arrow((7.4, 3.1), (8.3, 3.1), color="ink", width=1.6)
    bars = list(zip((114, 116, 118), halogens(1, 1), strict=True))
    s = mass(c, (8.5, 13.2, 1.35, 5.6), bars, 112.5, 119.5, (114, 116, 118), width=7, mark=False)
    for m, h in bars:
        s.name(m, h / 100, f"{h:.1f}" if h < 99 else "100")
