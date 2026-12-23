"""A2, Chapter 3, fig:twp-table. The table of two draws for two bromine atoms, and the three peaks that it gives."""

from _a2_03 import FULL, figure, halogen, halogens, mass, page, square


@figure("a2-03-table-of-two-draws", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A square with four fields. Balls with 79 and 81 stand at its left side and at its top. The fields have the "
            "masses 158, 160, 160 and 162 with the chances 0.2569, 0.2500, 0.2500 and 0.2431. The two fields with 160 are "
            "shaded. On the right are three bars at 158, 160 and 162 with 51, 100 and 49.")
def table_of_two_draws(c):
    page(c, FULL, 2.95)
    nums = ("79", "81")
    square(c, 1.75, 0.4, 2.7, lambda k, x, y: halogen(c, x, y, 0.42, "Br", k == 1, nums[k]), lambda k, x, y: halogen(c, x, y, 0.42, "Br", k == 1, nums[k]),
           (("0.2569", "0.2500"), ("0.2500", "0.2431")), (("158", "160"), ("160", "162")), ((0, 1), (1, 0)))
    c.arrow((7.4, 3.1), (8.3, 3.1), color="ink", width=1.6)
    s = mass(c, (8.5, 13.2, 1.35, 5.6), list(zip((158, 160, 162), halogens(0, 2), strict=True)), 156.5, 163.5, (158, 160, 162), width=7, mark=False)
    for m, h in zip((158, 160, 162), halogens(0, 2), strict=True):
        s.name(m, h / 100, f"{h:.1f}" if h < 99 else "100")
