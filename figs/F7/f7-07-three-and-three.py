"""F7, Chapter 7, fig:apt-three-three. Three red and three blue corners: at one face, or in a belt."""

from _f7_07 import BALL, heaps, octahedron, page

from chb.figlib import FULL, figure


@figure("f7-07-three-and-three", size=(FULL, 2.4), kind="drawing",
        alt="Two octahedra. At the left the three red corners belong to one face, which has a tint, and the three blue ones to the opposite face. At the right the red corners lie on a belt: up, front and down. The blue ones lie on a second belt that crosses it.")
def fac_mer(c):
    page(c, FULL, 2.4)
    cases = (("RRRBBB", "fac", (3.4, 3.4)), ("RRBBBR", "mer", (10.1, 3.4)))
    for word, name, at in cases:
        heap = next(h for h in heaps("RRRBBB") if word in h)
        assert len(heap) == {"fac": 8, "mer": 12}[name]
        v = (*((-32, 34) if name == "fac" else (16, 14)), 1.75, at)
        spot = octahedron(c, v, word, r=0.3, width=1.0, faces=[(1, 2, 3)] if name == "fac" else [])
        if name == "mer":
            c.path([spot[1], spot[2], spot[6]], color=BALL["R"], width=3.2)
            octahedron(c, v, word, r=0.3, width=0.01)
        c.text((at[0], 0.75), name, size="large")
        c.text((at[0], 0.25), f"{len(heap)} of the 20 drawings", size="small")
