"""O2, Chapter 9, fig:bnz-lab-stairs. The empty stairs for the lab on paper: one mark is 25 kJ/mol."""

from _o2_09 import page, sticks, words

from chb.figlib import FULL, figure

H = 3.3


@figure("o2-09-lab-stairs-to-draw", size=(FULL, H), aspect="auto", kind="graph",
        alt="An empty frame. On the left a scale with 16 marks from 0 to 375 kJ/mol, one mark for each 25. The floor is cyclohexane. Four columns wait for a step: cyclohexene, the ring with two "
            "double bonds, benzene, and three separate double bonds.")
def stairs(c):
    page(c, FULL, H)
    zero, u = 1.95, 0.385
    c.path([(1.5, zero), (1.5, zero + 15.6 * u)], color="ink", width=1.0, arrow="->")
    for k in range(16):
        y = zero + k * u
        c.path([(1.5, y), (13.3, y)], color="muted", width=1.4 if k == 0 else 0.4, dash="solid" if k == 0 else "dotted")
        c.path([(1.4, y), (1.6, y)], color="ink", width=1.0)
        if k % 4 == 0:
            words(c, 1.3, y, f"${25 * k}$", pos="left")
    words(c, 1.75, zero + 15.75 * u, "kJ/mol", pos="right")
    words(c, 3.1, zero + 0.22, "cyclohexane", "muted")
    for k, d in enumerate(((0,), (0, 2), (0, 2, 4))):
        sticks(c, 3.1 + 2.85 * k, 0.95, 6, d, bondlength=0.62, width=1.2)
    words(c, 11.65, 1.15, "three separate")
    words(c, 11.65, 0.72, "double bonds")
    for k in range(3):
        c.path([(4.525 + 2.85 * k, 0.4), (4.525 + 2.85 * k, zero + 15 * u)], color="muted", width=0.5)
