"""Six drawings of an octahedron with four A and two B, for a problem of F4 and for its answer. The numbers are the places of the two B."""

from _f4_complex import ACROSS, octahedron, places
from _f4_counts import OCTAHEDRON, forms

PLACES = ((0, 1), (2, 3), (2, 4), (0, 5), (3, 5), (1, 4))
TRANS = [ACROSS[p] == q for p, q in PLACES]
AT = [(2.35 + 4.4 * (k % 3), 5.95 - 3.95 * (k // 3)) for k in range(6)]
assert TRANS == [True, False, True, False, True, False] and forms(OCTAHEDRON, "AAAABB") == 2


def six(c, under=None):
    """Draws the six. under is called with (k, the two places of the B) before each drawing."""
    for k, (x, y) in enumerate(AT):
        at = places(x, y, 1.15)
        if under:
            under(k, at[PLACES[k][0]], at[PLACES[k][1]])
        octahedron(c, x, y, "M", ["B" if p in PLACES[k] else "A" for p in range(6)], s=1.15, r=0.34, m=0.31)
        c.text((x - 1.75, y + 1.2), rf"\textbf{{{k + 1}}}")
