"""F7, Chapter 4, fig:mtb-two-in-space. Ammonia with one marked hydrogen atom after a turn and a mirror, in both orders."""

import math

from _f7 import MIRROR, _spot, axis, page, plane
from _f7_04 import PLACE, TEX, colour, moved, then

from chb.figlib import FULL, figure, models, molecules

WAY, SCALE = (0, 48), 1.12


def atoms():
    """Ammonia with nitrogen up and the hydrogen atoms over the places 1, 2, 3 of the table."""
    r, y = 0.9377, -0.3816
    return [(0, 0, 0)] + [(r * math.cos(math.radians(a)), y, -r * math.sin(math.radians(a))) for a in PLACE]


@figure("f7-04-ammonia-two-moves", size=(FULL, 2.8), kind="molecule-3d",
        alt="Two rows with three pictures of ammonia, seen from above. One hydrogen atom has a red ring, at first at place 1 on the right. Above, the turn by one third carries it to place 2, and the mirror through place 1 carries it to place 3. Below, the mirror leaves it at place 1, and the turn carries it to place 2.")
def two(c):
    page(c, FULL, 2.8)
    mol = molecules.structure("structures/ammonia.yaml")
    xyz = atoms()
    for y, first, second in ((5.5, "C3", "s1"), (2.0, "s1", "C3")):
        state = "abc"
        for k, name in enumerate(("E", first, second)):
            state = moved(state, name)
            at = (1.85 + 4.7 * k, y)
            v = (*WAY, SCALE, at)
            spot, z = _spot(xyz[1 + state.index("a")], *v)
            parts = [(z + 9, lambda p=spot: c.circle(p, 0.44, color="#BE123C", width=1.6))]
            following = (first, second, None)[k]
            if following == "C3":
                parts += axis(c, (0, 1, 0), 3, *v, half=1.0)
            elif following:
                parts += plane(c, (0, 0, 1), *v, half=1.35, up=(0, 1, 0))
            models.molecule(c, mol, *WAY, scale=SCALE, at=at, xyz=xyz, more=parts)
            if following:
                c.arrow((at[0] + 1.75, y), (at[0] + 2.95, y), color=colour(following), width=1.4, dash="dashed" if following[0] == "s" else "solid")
                c.label((at[0] + 2.35, y + 0.35), TEX[following], pos="center", color=colour(following))
        end = moved("abc", then(second, first)).index("a")
        assert state.index("a") == end == {"C3": 2, "s1": 1}[first]
        c.text((1.85 + 9.4, y - 1.68), f"the mark is at place {end + 1}", size="small", tick=True)
    c.segment((0.3, 3.45), (13.1, 3.45), color="light", width=0.8)
    assert MIRROR == colour("s1")
