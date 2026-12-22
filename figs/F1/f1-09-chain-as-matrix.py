"""F1, Chapter 9, fig:eig-chain-as-matrix. The boxes of the chain above, and the table of slopes that comes from them."""

from _f1_09 import CHAIN_WORDS, FIRST, SECOND, THIRD, matrix

from chb.figlib import FULL, figure

INK = (FIRST, SECOND, THIRD)


@figure("f1-09-chain-as-matrix", size=(FULL, 1.75), kind="drawing",
        alt="Left: three boxes A, B and C in a row, with an arrow of 0.20 per minute from A to B and one of 0.050 from B to C. Right: the "
            "matrix with the columns minus 0.20, 0.20, 0 for A, then 0, minus 0.050, 0.050 for B, and three zeros for C. The rows are the "
            "slopes of A, B and C.")
def chain_as_matrix(c):
    for x, s, k in ((0, "A", FIRST), (2.9, "B", SECOND), (5.8, "C", THIRD)):
        c.rounded_rect(x - 0.5, -0.5, x + 0.5, 0.5, 0.12, color=k, width=1.4)
        c.text((x, 0), s, pos="center", gap=0, color=k)
    for x, w, k, a, b in ((0, "0.20", FIRST, "A", "B"), (2.9, "0.050", SECOND, "B", "C")):
        c.arrow((x + 0.65, 0), (x + 2.25, 0), color=k, width=1.8)
        c.text((x + 1.45, 0.4), w, pos="center", gap=0, color=k)
        c.text((x + 1.45, -0.55), f"− for {a}", pos="center", gap=0, color="muted")
        c.text((x + 1.45, -0.98), f"+ for {b}", pos="center", gap=0, color="muted")
    x0 = 10.4
    matrix(c, (x0, 0), CHAIN_WORDS, INK, dx=1.35, dy=0.75, shade=(0, 1))
    for j, s in enumerate("ABC"):
        c.text((x0 + (j - 1) * 1.35, 1.5), "one " + s, pos="center", gap=0, color=INK[j])
        c.text((x0 + 2.4, (1 - j) * 0.75), "slope of " + s, pos="right", gap=0, color=INK[j])
    c.view(-0.6, 14.6, -1.6, 1.8)
