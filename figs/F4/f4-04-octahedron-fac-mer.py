"""F4, Chapter 4, fig:cpx-fac-mer. The two forms of an octahedron with three A and three B."""

from _f4_complex import ACROSS, octahedron, page, places, tint
from _f4_tags import MARK, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-octahedron-fac-mer", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Two octahedra with M in the middle, three balls A and three balls B. Left, fac: the three B are at the top and at the "
            "two places in front, and a tinted triangle joins them as one face. Right, mer: the three B are at the top, in front "
            "on the left and at the bottom, on one line round the metal.")
def octahedron_fac_mer(c):
    page(c, FULL, 2.2)
    for x, with_b, name in ((3.5, (0, 2, 3), "fac"), (9.9, (0, 2, 1), "mer")):
        y, at = 3.1, places(x, 3.1, 1.75)
        pairs = sum(ACROSS[k] in with_b for k in with_b) // 2
        assert pairs == (0 if name == "fac" else 1)
        if name == "fac":
            c.polygon([at[k] for k in with_b], fill=tint(MARK, 0.8), color=MARK, width=1.0)
        else:
            c.path([at[k] for k in with_b], color=tint(MARK, 0.55), width=7.0)
        octahedron(c, x, y, "M", ["B" if k in with_b else "A" for k in range(6)], s=1.75, r=0.36, m=0.33)
        c.text((x, 0.4), rf"{STRUT}\textit{{{name}}}", color=MARK)
