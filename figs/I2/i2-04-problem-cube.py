"""I2, Chapter 4, fig:cfs-problem-cube. Two clouds between eight charges on the corners of a cube."""

from _i2_04 import CUBE, GREY, cloud, d, page, seen

from chb.figlib import FULL, figure


@figure("i2-04-problem-cube", size=(FULL, 2.3), aspect="auto", kind="orbital",
        alt="Two cubes with a charge on each corner. In the left one a cloud with two long lobes up and down and a ring, whose lobes point at the middle of two faces. In the right one a "
            "clover leaf, whose four lobes point at the middle of four edges.")
def problem_cube(c):
    page(c, FULL, 2.3)
    s, reach = 1.45, 1.75
    for x, name, turn in ((3.5, "z2", 24), (10.0, "yz", 42)):
        o = (x, 3.3)
        put = lambda p, o=o, turn=turn: (o[0] + s * reach * seen(p, turn, 18)[0], o[1] + s * reach * seen(p, turn, 18)[1])        # noqa: E731
        for i, p in enumerate(CUBE):
            for q in CUBE[i + 1:]:
                if sum(abs(u - v) > 1e-9 for u, v in zip(p, q, strict=True)) == 1:
                    c.segment(put(p), put(q), color="light", width=0.9)
        cloud(c, o, name, s, turn=turn, tilt=18, hue=GREY, charges=CUBE, reach=reach, r=0.2, axes=0)
        c.text((x, 0.35), r"\strut " + d(name), gap=0)
