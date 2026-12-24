"""I2, Chapter 3, fig:cis-count-table. Five formulas on the octahedron: the forms, and the number of drawings of each."""

from _i2_03 import forms, mini, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

ROWS = (("MA4B2", r"$\mathrm{MA_4B_2}$"), ("MA4BC", r"$\mathrm{MA_4BC}$"), ("MA3B3", r"$\mathrm{MA_3B_3}$"), ("MA3B2C", r"$\mathrm{MA_3B_2C}$"),
        ("MA2B2C2", r"$\mathrm{MA_2B_2C_2}$"))


@figure("i2-03-count-table", size=(FULL, 3.55), aspect="auto", kind="structure",
        alt="A table with five formulas. Beside each one its forms stand as small octahedra, with the number of drawings: four A and two B have 3 and 12, "
            "together 15; four A, one B and one C have 6 and 24, together 30; three and three have 8 and 12, together 20; three, two and one have 12, 24 "
            "and 24, together 60; two of each have 6, 12, 12, 12, 24 and 24, together 90.")
def count_table(c):
    page(c, FULL, 3.55)
    t = tb.Table(c, [[words, "", str(sum(n for _, n, _ in forms(key, "octahedron")[0]))] for key, words in ROWS],
                 head=["formula", "forms, and the number of drawings of each", "all"], height=1.42, widths=[2.1, 9.8, 1.2], at=(0.12, 8.95))
    for i, (key, _) in enumerate(ROWS):
        found = sorted(forms(key, "octahedron")[0], key=lambda z: z[1])
        for k, (places, n, _) in enumerate(found):
            x, y = 2.85 + 1.6 * k, t.y(i)
            mini(c, x, y, places, s=0.5, r=0.13)
            c.text((x + 0.58, y), rf"\strut {n}", pos="right", gap=0, size="footnotesize")
    c.text((2.3, 0.28), r"\strut open: A", pos="right", gap=0, color="mutedtext")
    c.text((4.2, 0.28), r"\strut light: B", pos="right", gap=0, color="mutedtext")
    c.text((6.0, 0.28), r"\strut dark: C", pos="right", gap=0, color="mutedtext")
