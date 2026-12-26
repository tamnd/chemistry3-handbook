"""F7, Chapter 10, fig:cmb-clouds-of-water. The four filled outer orbitals of water as a sketch."""

from _f7_10 import WATER, frame, page, paint, small_row, water_cloud

from chb.figlib import FULL, figure

LEVELS = (("2a1", "A1", 2, 32.4), ("1b2", "B2", 1, 18.7), ("3a1", "A1", 3, 14.8), ("1b1", "B1", 1, 12.6))


@figure("f7-10-clouds-of-water", size=(FULL, 1.85), kind="orbital",
        alt="Four pictures of water with clouds. 2a1: a large plus cloud on oxygen and a small plus cloud on each hydrogen atom. 1b2: a p cloud from side to side, its plus half faces a hydrogen atom with plus and its minus half one with minus. 3a1: a large plus part upward, away from the hydrogen atoms, a small minus part downward, and minus on both hydrogen atoms. 1b1: a p cloud that points to the reader, and nothing on the hydrogen atoms. Under each stands its price: 32.4, 18.7, 14.8 and 12.6 electronvolts.")
def clouds(c):
    page(c, FULL, 1.85)
    for k, (name, r, n, price) in enumerate(LEVELS):
        v = (30, 14, 1.18, (1.75 + 3.35 * k, 2.8))
        paint([*frame(c, v, WATER), *water_cloud(c, v, name)])
        c.label((v[3][0], 0.95), small_row(r, n), pos="center")
        c.text((v[3][0], 0.4), f"{price} eV", size="small", color="mutedtext")
