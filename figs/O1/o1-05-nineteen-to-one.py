"""O1, Chapter 5, fig:trn-nineteen. Twenty rings with a methyl group: nineteen outward, one upright."""

from _o1_05r import METHYL, OUTWARD, UPRIGHT, chair, outward_share, page

from chb.figlib import WIDE, figure

H = 2.3
UP = 13
assert round(20 * outward_share(METHYL)) == 19


@figure("o1-05-nineteen-to-one", size=(WIDE, H), aspect="auto", kind="particles",
        alt="Four rows of five small chairs. In nineteen of them the marked group points outward. In one, in the third row, it stands upright.")
def nineteen(c):
    page(c, WIDE, H)
    q = chair()
    for k in range(20):
        o = (1.25 + 2.08 * (k % 5), 5.05 - 1.42 * (k // 5))
        p = [o + 0.62 * a[0] for a in q]
        c.path(p, closed=True, color="ink", width=1.0)
        ink = UPRIGHT if k == UP else OUTWARD
        end = o + 0.62 * (q[0][0] + 0.8 * (q[0][1 if k == UP else 2] - q[0][0]))
        c.segment(p[0], end, color=ink, width=1.3)
        c.circle(end, 0.12, n=24, color=ink, fill=ink)
