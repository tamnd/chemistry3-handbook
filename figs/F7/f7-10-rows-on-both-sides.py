"""F7, Chapter 10, fig:cmb-rows-on-both-sides. The orbitals of oxygen and the combinations of hydrogen in water, sorted by rows."""

from _f7_10 import DARK, PAPER, atom, bond, p_cloud, page, paint, row, s_cloud, square

from chb.figlib import FULL, figure

O, H1, H2 = (0, 0, 0), (0, 0.76, -0.59), (0, -0.76, -0.59)


def frame(c, v):
    return [*bond(c, v, O, H1), *bond(c, v, O, H2), *atom(c, v, O, lift=9), *atom(c, v, H1), *atom(c, v, H2)]


@figure("f7-10-rows-on-both-sides", size=(FULL, 3.1), kind="orbital",
        alt="Three bands one above the other. Band a1: at the left the round 2s cloud and the upright 2p cloud of oxygen, at the right both hydrogen atoms with plus. Band b2: at the left the 2p cloud that lies from side to side, at the right one hydrogen atom with plus and one with minus. Band b1: at the left the 2p cloud that points to the reader, at the right an empty field with the words nobody here.")
def bands(c):
    page(c, FULL, 3.1)
    turn, tilt, s = 28, 14, 0.95
    c.text((4.0, 7.55), "the oxygen atom")
    c.text((11.0, 7.55), "the two hydrogen atoms")
    for k, name in enumerate(("A1", "B2", "B1")):
        y = 6.1 - 2.45 * k
        square(c, (0.1, y - 1.1), (13.35, y + 1.1), color="light", fill=PAPER if k != 2 else None, width=0.9)
        c.label((0.65, y), row(name, small=True), pos="center")
        def put(x, clouds, y=y):
            v = (turn, tilt, s, (x, y + 0.12))
            paint([*frame(c, v), *clouds(v)])
        if name == "A1":
            put(2.9, lambda v: s_cloud(c, v, O, 0.55, 1))
            put(5.6, lambda v: p_cloud(c, v, O, (0, 0, 1), 0.95))
            put(11.0, lambda v: s_cloud(c, v, H1, 0.42, 1) + s_cloud(c, v, H2, 0.42, 1))
            c.text((2.9, y - 0.93), "2s", size="small")
            c.label((6.35, y - 0.7), r"2\mathrm{p}_z", pos="center", size="small")
        elif name == "B2":
            put(4.2, lambda v: p_cloud(c, v, O, (0, 1, 0), 0.95))
            put(11.0, lambda v: s_cloud(c, v, H1, 0.42, 1) + s_cloud(c, v, H2, 0.42, -1))
            c.label((5.6, y - 0.7), r"2\mathrm{p}_y", pos="center", size="small")
        else:
            put(4.2, lambda v: p_cloud(c, v, O, (1, 0, 0), 0.95))
            c.label((5.6, y - 0.7), r"2\mathrm{p}_x", pos="center", size="small")
            c.text((11.0, y), "nobody here", color="mutedtext")
        if name != "B1":
            c.segment((7.4, y), (9.3, y), color=DARK, width=1.8)
            c.text((8.35, y + 0.3), "can meet", size="small")
