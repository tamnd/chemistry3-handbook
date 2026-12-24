"""F7, Chapter 7, fig:apt-tetrahedron. The table of the tetrahedron, with the tool of each row and the order of the work."""

from _f7_07 import ROWS, TURN, page, table, tint

from chb.figlib import FULL, figure

STEP = {"A1": (1, "ones"), "A2": (1, "minus for a move that makes a left hand"), "E": (4, "what is left"), "T1": (3, r"$\mathrm{T_2}$ times $\mathrm{A_2}$"), "T2": (2, "the arrows $x$, $y$ and $z$")}


@figure("f7-07-table-of-the-tetrahedron", size=(FULL, 1.9), kind="drawing",
        alt="The table of Td with five rows. Beside each row a ring with the number of the step, and the tool. Step 1: A1, ones, and A2, minus for a move that makes a left hand. Step 2: T2, the arrows x, y and z. Step 3: T1, T2 times A2. Step 4: E, what is left.")
def tetrahedron(c):
    page(c, FULL, 1.9)
    a, b, d = ROWS["Td"]["T2"], ROWS["Td"]["A2"], ROWS["Td"]["T1"]
    assert tuple(p * q for p, q in zip(a, b, strict=True)) == d
    x, y, w, h = 0.1, 4.55, 1.02, 0.72
    right, _ = table(c, x, y, "Td", w=w, h=h, first=1.0, more=False)
    for k, r in enumerate(ROWS["Td"]):
        n, word = STEP[r]
        q = (right + 0.45, y - (k + 1.5) * h)
        c.circle(q, 0.25, color=TURN, fill=tint(TURN, 0.85), width=1.0)
        c.text(q, str(n), size="small")
        c.text((q[0] + 0.42, q[1]), word, pos="right", gap=0, size="small")
