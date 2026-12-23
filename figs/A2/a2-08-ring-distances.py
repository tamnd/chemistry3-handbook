"""A2, Chapter 8, fig:cpl-ring-distances. One hydrogen on a ring and its neighbours at three distances."""

from _a2_08 import BIG, FULL, GREY, PROTON, SMALL, STRUT, draw, figure, math, molecules, page

BOND, STUB = 1.0, 0.65
WORDS = {1: (BIG, "8 Hz"), 2: (SMALL, "2 Hz"), 3: (GREY, "nearly 0")}


def circle(c, x, y, groups):
    """A ring with our hydrogen on the left below, letters at the places of groups, and the step at each other hydrogen."""
    draw(c, molecules.structure("structures/benzene.yaml"), x, y, BOND)
    for k in range(6):
        a = math.radians(210 - 60 * k)                  # k is the number of bonds of the ring from our hydrogen
        u, far = (math.cos(a), math.sin(a)), min(k, 6 - k)
        at = lambda r, u=u: (x + r * u[0], y + r * u[1])
        ink = PROTON if k == 0 else GREY if k in groups else WORDS[far][0]
        c.segment(at(BOND), at(BOND + STUB), color=ink, width=1.6)
        c.circle(at(BOND + STUB + 0.27), 0.27, color=ink, fill="white", width=2.4 if k == 0 else 1.2 if k not in groups else 0.01)
        c.text(at(BOND + STUB + 0.27), STRUT + ("H" if k not in groups else groups[k]), color=ink)
        if k and k not in groups:
            side = "above" if u[1] > 0.9 else "below" if u[1] < -0.9 else "right" if u[0] > 0 else "left"
            c.text(at(BOND + STUB + 0.27), STRUT + WORDS[far][1], color=ink, pos=side, gap=10)


@figure("a2-08-ring-distances", size=(FULL, 2.95), aspect="auto", kind="structure",
        alt="Two rings of benzene with one hydrogen in blue. Left, the two hydrogens next door carry 8 Hz, the two with one place between 2 Hz, and the one opposite nearly 0. "
            "Right, three places carry groups X, Y and Z, and only two neighbours are left, one with 8 Hz and one with 2 Hz.")
def distances(c):
    page(c, FULL, 2.95)
    circle(c, 3.6, 3.95, {})
    circle(c, 10.0, 3.95, {1: "X", 3: "Y", 4: "Z"})
    c.text((3.6, 0.35), STRUT + "all places taken by hydrogen", color=GREY)
    c.text((10.0, 0.35), STRUT + "three groups: three voices fewer", color=GREY)
