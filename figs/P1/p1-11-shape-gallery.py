"""P1, Chapter 11, fig:sha-shape-gallery. The 13 shapes: two to six groups, with none to three lone pairs."""

from chb.figlib import FULL, domains, figure

WORDS = {"trigonal planar": ("trigonal", "planar"), "trigonal pyramidal": ("trigonal", "pyramid"),
         "trigonal bipyramidal": ("trigonal", "bipyramid"), "square pyramidal": ("square", "pyramid"),
         "square planar": ("square", "planar"), "octahedral": ("octahedron",), "tetrahedral": ("tetrahedron",)}
VIEW = {2: (20, 12), 3: (12, 14), 4: (20, 12), 5: (30, 14), 6: (25, 14)}


@figure("p1-11-shape-gallery", size=(FULL, 3.6), kind="molecule-3d",
        alt="A table of 13 models. The columns have two to six groups, the rows none to three lone pairs. Without lone "
            "pairs: linear, trigonal planar, tetrahedron, trigonal bipyramid, octahedron. With one: bent, trigonal "
            "pyramid, seesaw, square pyramid. With two: bent, T-shaped, square planar. With three: linear.")
def shape_gallery(c):
    dx, dy, count = 2.32, 2.13, 0
    for n in range(2, 7):
        c.text(((n - 1) * dx, 1.35), f"{n} groups", pos="center", color="mutedtext")
        for lone in range(4):
            if (n, lone) not in domains.NAMES:
                continue
            count += 1
            at = ((n - 1) * dx, -lone * dy)
            turn, tilt = VIEW[n]
            if (n, lone) == (4, 2):
                turn, tilt = 26, 6
            domains.groups(c, n, lone, centre="", ends="", turn=turn, tilt=tilt, scale=0.4, at=at)
            name = domains.names(n, lone)[1]
            for k, word in enumerate(WORDS.get(name, (name,))):
                c.text((at[0], at[1] - 0.88 - 0.33 * k), word, pos="center")
    assert count == 13
    for lone in range(4):
        for k, word in enumerate((("no", "one", "two", "three")[lone], "lone pair" + ("" if lone == 1 else "s"))):
            c.text((-0.15, -lone * dy + 0.17 - 0.36 * k), word, pos="center", color="mutedtext")
