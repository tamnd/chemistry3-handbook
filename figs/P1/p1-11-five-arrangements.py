"""P1, Chapter 11, fig:sha-five-arrangements. The best places of two to six groups, as clouds and as atoms."""

from chb.figlib import FULL, domains, figure

VIEW = {2: (20, 10), 3: (0, 0), 4: (20, 12), 5: (25, 12), 6: (25, 14)}


@figure("p1-11-five-arrangements", size=(FULL, 3.1), panels=10, cols=5, share=False, kind="molecule-3d",
        alt="Two rows with five pictures each. Above, two to six drops that are tied at one point. Below, the same "
            "directions as an atom A with two to six atoms X round it: a line, a flat triangle, a tetrahedron, a double "
            "pyramid on a triangle and an octahedron.")
def five_arrangements(*panels):
    for n, above, below in zip(range(2, 7), panels[:5], panels[5:], strict=True):
        turn, tilt = VIEW[n]
        domains.groups(above, n, clouds=True, centre="", turn=turn, tilt=tilt, scale=0.6)
        domains.groups(below, n, turn=turn, tilt=tilt, scale=0.6)
        above.caption = f"{n} groups"
        below.caption = domains.names(n)[0]
