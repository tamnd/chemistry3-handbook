"""O3, Chapter 3: how the barrier was found."""

from _o3_03 import entropy
from _o3_03_draw import FULL, page, axes, BACK, CENTRE, computed, GREY, kill, leave, np, tint, words, figure


@figure("o3-03-how-the-barrier-was-found", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five open points: the computed entropy of ethane at 184.1 kelvin for hills of 0, 4, 8, 12 and 16 kilojoules per "
            "mole. It falls from 213.7 to 206.0 joules per kelvin and mole. A band at 207.4 plus or minus 0.6 is the measured "
            "value. Only the point at 12 lies in the band.")
def how_the_barrier_was_found(c):
    page(c, FULL, 2.7)
    at = axes(c, (1.7, 12.9, 1.15, 6.1), (-1, 17), (205, 215), [0, 4, 8, 12, 16], [206, 208, 210, 212, 214], "height of the hill, kJ/mol", "entropy, J/(K mol)")
    low, high = at(-1, 206.8), at(17, 208.0)
    c.polygon([low, (high[0], low[1]), high, (low[0], high[1])], fill=tint(CENTRE, 0.82), color=None, layer=BACK)
    c.segment(at(-1, 207.4), at(17, 207.4), color=CENTRE, width=1.0)
    words(c, at(-0.7, 0)[0], at(0, 206.4)[1], "measured: 207.4 with an error of 0.6", CENTRE, pos="right")
    t = np.linspace(0, 16.5, 34)
    c.path([at(u, entropy(float(u))) for u in t], color=GREY, width=0.9, dash="dashed")
    for v in (0, 4, 8, 12, 16):
        computed(c, *at(v, entropy(v)), r=0.09)
    p = at(0, entropy(0))
    kill(c, p[0] + 0.5, p[1] + 0.02, "a free turn: ruled out")
    p = at(12, entropy(12))
    leave(c, p[0] + 0.1, p[1] + 0.95, "about 12: agrees")
