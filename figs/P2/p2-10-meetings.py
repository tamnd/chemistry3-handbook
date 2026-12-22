"""P2, Chapter 10, fig:sto-meetings. Each line joins a calcium ion with a carbonate ion that it could meet."""

from _p2_10 import disc

from chb.figlib import FULL, figure

GLASS = ((2, 3), (4, 3), (4, 6))
assert [a * b for a, b in GLASS] == [6, 12, 24]


@figure("p2-10-meetings", size=(FULL, 2.7), panels=3, kind="particles",
        alt="Three drawings. Calcium ions stand in a column on the left, carbonate ions on the right, and a line joins each "
            "calcium ion with each carbonate ion. 2 calcium and 3 carbonate ions have 6 lines, 4 and 3 have 12 lines, 4 and "
            "6 have 24 lines.")
def meetings(*panels):
    for c, (a, b) in zip(panels, GLASS, strict=True):
        left = [(1.0, 4.2 + 1.4 * (k - (a - 1) / 2)) for k in range(a)]
        right = [(6.2, 4.2 + 1.4 * (k - (b - 1) / 2)) for k in range(b)]
        for p in left:
            for q in right:
                c.segment(p, q, color="muted", width=0.8)
        for p in left:
            disc(c, p, "Ca^2+")
        for q in right:
            disc(c, q, "CO3^2-")
        c.text((3.6, -0.6), f"{a} × {b} = {a * b} pairs")
        c.view(0.2, 7.0, -1.1, 8.5)
