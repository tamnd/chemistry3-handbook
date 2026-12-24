"""I2, Chapter 3, fig:cis-problem-square. Four different ligands on a square and on a tetrahedron."""

from _i2_03 import page, panel, square, tetrahedron

from chb.figlib import FULL, figure


@figure("i2-03-problem-count-a-square", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="On the left a metal with four different ligands A, B, C and D at the corners of a flat square, A across from C. On the right the same four "
            "ligands at the corners of a tetrahedron.")
def problem_count_a_square(c):
    page(c, FULL, 1.95)
    for k, words in enumerate(("a square", "a tetrahedron")):
        x = 3.4 + 6.66 * k
        panel(c, x - 3.27, 0.1, x + 3.27, 4.85)
        if k == 0:
            square(c, x, 2.85, "M", list("ABCD"), s=1.5, frame=True)
        else:
            tetrahedron(c, x, 2.7, "M", list("ABCD"), s=1.5)
        c.text((x, 0.5), r"\strut " + words, gap=0)
