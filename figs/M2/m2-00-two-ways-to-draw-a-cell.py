"""M2, How to use this book, fig:m2-two-ways-to-draw-a-cell. One cell of salt as places, as full balls and as a body."""

from _m2_00 import FULL, ONE, Scene, cells, figure, page, salt_sites, words

W, H = 2.54 * FULL, 2.35
A = float(cells("cells")["9003308"]["a_pm"])
NA, CL = 102 / A, 181 / A                                  # Shannon's radii for six neighbours
MID = (0.5, 0.5, 0.5)


@figure("m2-00-two-ways-to-draw-a-cell", size=(FULL, H), aspect="auto", kind="structure",
        alt="The same cell of salt three times. Left, small balls at the places of the ions with the box around them, and one sees through. Middle, balls as large as the ions, which touch and hide the inside. "
            "Right, only the box and one body in its middle, an octahedron with chloride ions at its six corners and a sodium ion inside.")
def draw(c):
    page(c, FULL, H)
    for k, head in enumerate(("the places", "the room they take", "one ion and its neighbours")):
        x = 2.3 + 4.43 * k
        words(c, x, 0.35, head, "ink")
        s = Scene(c, at=(x, 3.35), k=2.75 if k != 1 else 2.35)
        if k != 1:
            s.box()
        if k < 2:
            for p, name, q in salt_sites():
                s.ball(p, name, r=(0.065, 0.1)[name == "Cl"] if k == 0 else (NA, CL)[name == "Cl"], charge=q, show="none")
        else:
            tips = [tuple(m + d * (i == j) for j, m in enumerate(MID)) for i in range(3) for d in (-0.5, 0.5)]
            for a in tips[:2]:
                for b in tips[2:4]:
                    for e in tips[4:]:
                        s.face([a, b, e], ONE, k=0.6, opacity=0.55)
            for t in tips:
                s.ball(t, "Cl", r=0.1, show="none")
            s.ball(MID, "Na", r=0.065, show="none")
        s.paint()
