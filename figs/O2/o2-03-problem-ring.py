"""O2, Chapter 3, fig:imi-problem-ring. The open chain on the way from glutamate to proline. The drawing is the record glutamate-5-semialdehyde-l."""

from _o2_03 import figure, molecules, page, sk

record = molecules.structure("structures/glutamate-5-semialdehyde-l.yaml")


@figure("o2-03-problem-ring", size=(4.24, 1.35), aspect="auto", kind="structure",
        alt="A chain: a carbon atom with a group COO minus and a group NH2, then two CH2 groups, then an aldehyde group.")
def problem_ring(c):
    page(c, 4.24, 1.35)
    sk(c, record, 5.38, 1.72, 0.85)
