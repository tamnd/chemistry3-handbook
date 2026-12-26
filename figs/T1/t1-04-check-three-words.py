"""T1, Chapter 4, Section 3. fig:rxb-check-three-words. One table and three fractions."""

from _t1 import page, words

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 1.9
A_IN, A_OUT, P = 200, 120, 60
assert (A_IN - A_OUT, P / A_IN, (A_IN - A_OUT) / A_IN, P / (A_IN - A_OUT)) == (80, 0.3, 0.4, 0.75)


@figure("t1-04-check-three-words", size=(FULL, H), kind="drawing",
        alt="On the left a table in moles. A: 200 in, 120 out. P: 0 in, 60 out. One molecule of A gives one of P. On the right three fractions: 60 over 200, 80 over 200 and 60 over 80, each with an empty line for its name.")
def way(c):
    page(c, FULL, H)
    Table(c, [[str(A_IN), str(A_OUT)], ["0", str(P)]], head=["in", "out"], left=["A, mol", "P, mol"], at=(2.0, 3.9), height=0.62, widths=[1.3, 1.3])
    words(c, 2.75, 1.2, "one A gives one P", colour="mutedtext")
    for x, a, b in ((6.6, P, A_IN), (9.2, A_IN - A_OUT, A_IN), (11.8, P, A_IN - A_OUT)):
        words(c, x, 3.55, str(a), size="large")
        c.segment((x - 0.55, 3.15), (x + 0.55, 3.15), width=1.2)
        words(c, x, 2.75, str(b), size="large")
        c.segment((x - 0.95, 1.2), (x + 0.95, 1.2), color="muted", width=0.8)
