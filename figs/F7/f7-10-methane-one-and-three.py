"""F7, Chapter 10, fig:cmb-methane-one-three. The orbital 2a1 of methane and the three of 1t2 as a sketch."""

from _f7_10 import METHANE, SIGNS, frame, methane_cloud, page, paint, small_row

from chb.figlib import FULL, figure

WAY = ("", "x", "y", "z")


@figure("f7-10-methane-one-and-three", size=(FULL, 1.95), kind="orbital",
        alt="Four pictures of methane with clouds. 2a1: a round plus cloud on carbon and a small plus cloud on each of the four hydrogen atoms. Then three times 1t2: a p cloud on carbon along x, along y and along z. Two hydrogen atoms on its plus side have plus, and two on its minus side have minus.")
def four(c):
    page(c, FULL, 1.95)
    for k, signs in enumerate(SIGNS):
        assert sum(signs) == (0 if k else 4)
        v = (28, 16, 1.25, (1.75 + 3.35 * k, 3.05))
        paint([*frame(c, v, METHANE), *methane_cloud(c, v, k)])
        c.label((v[3][0], 1.0), small_row("T2", 1) if k else small_row("A1", 2), pos="center")
        c.text((v[3][0], 0.45), f"follows ${WAY[k]}$" if k else "all alike", size="small", color="mutedtext")
