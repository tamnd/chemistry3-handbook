"""S14, Chapter 11, fig:gia-net-of-diamond. The net of diamond grows from one atom in two steps."""

from _s14_11 import MARK, STRUT, View, grown, page, paint

from chb.figlib import FULL, figure


@figure("s14-11-net-of-diamond", size=(FULL, 2.2), kind="crystal",
        alt="Three steps from left to right. One dark atom with four short lines. The same atom with its four neighbours in the corners of a tetrahedron, each with three short lines. "
            "The same net with 17 atoms, and 36 short lines at its edge.")
def net_of_diamond(c):
    page(c, FULL, 2.2)
    for x, n, words in ((1.7, 0, "1 atom"), (5.4, 1, "5 atoms"), (10.5, 2, "17 atoms")):
        places, level, bonds, stubs = grown(n)
        assert len(places) == int(words.split()[0])
        paint(c, View(x, 2.95, 0.78, az=17, el=14), places, bonds, stubs, r=0.17, colours={i: MARK for i, k in enumerate(level) if k == 0}, depth=(-3.0, 2.2))
        c.text((x, 0.35), STRUT + words)
