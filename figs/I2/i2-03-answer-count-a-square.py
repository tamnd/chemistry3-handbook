"""I2, Chapter 3, fig:cis-answer-square. Three forms on a square and two hands on a tetrahedron."""

from _i2_03 import page, panel, square, tetrahedron

from chb.figlib import FULL, figure


@figure("i2-03-answer-count-a-square", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="Above, three squares with four different ligands. In the first B is across from A, in the second C, in the third D. Below, two tetrahedra with the same "
            "four ligands, which are mirror images of each other.")
def answer_count_a_square(c):
    page(c, FULL, 3.4)
    for k, around in enumerate(("ACBD", "ABCD", "ABDC")):
        x = 2.3 + 4.43 * k
        assert around[2] == "BCD"[k]
        panel(c, x - 2.12, 4.55, x + 2.12, 8.5)
        square(c, x, 6.75, "M", list(around), s=1.3, r=0.32, frame=True)
        c.text((x, 4.9), rf"\strut {around[2]} across from A", gap=0)
    panel(c, 0.18, 0.1, 13.28, 4.3)
    for x, around in ((3.4, "ABCD"), (10.06, "ACBD")):
        s = 1 if around == "ABCD" else -1
        at = tetrahedron(c, x, 2.35, "M", list(around), s=1.35, r=0.32) if s == 1 else turned_over(c, x, 2.35)
        assert at[0][1] > at[1][1]
    c.segment((6.73, 0.8), (6.73, 4.0), color="mutedtext", width=1.0, dash="dashed")
    c.text((6.73, 0.45), r"\strut mirror images", gap=0, color="mutedtext")


def turned_over(c, x, y, s=1.35, r=0.32, m=0.3):
    """The picture in a mirror: left and right change places, and near and far stay."""
    from _i2_complex import TETRA, ball, centre, hashed, plain, wedge
    at = [(x - s * u, y + s * v) for u, v in TETRA]
    hashed(c, (x, y), at[3], m, r)
    ball(c, at[3], "D", r)
    for k in (0, 1):
        plain(c, (x, y), at[k], m, r)
        ball(c, at[k], "AB"[k], r)
    centre(c, (x, y), "M", m)
    wedge(c, (x, y), at[2], m, r)
    ball(c, at[2], "C", r)
    return at
