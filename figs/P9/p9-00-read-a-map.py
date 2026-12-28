"""P9, How to use this book, fig:p9-read-a-map. The energy map of an excited molecule in six steps."""

from _p9_00 import (
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    SHINE,
    STAR,
    figure,
    light,
    page,
    state,
    turn,
    wavy,
    words,
)

H = 3.3
STEPS = ((INK, ("Up means more energy. To the right", "means nothing.")), (INK, ("A thick line is a state of the electrons.", "The thin ones above it: it shakes too.")),
         (SHINE, ("A straight arrow is light. Up: a", "photon is taken. Down: one is given.")), (HEAT, ("A wavy arrow is a step without light.",)),
         (STAR, ("A dashed arrow to the side turns a spin.", "T$_1$ stands aside for its spin, not its place.")), (DONE, ("No arrow here: that step is too slow to count.",)))


@figure("p9-00-read-a-map", size=(FULL, H), aspect="auto", kind="drawing",
        alt="An energy map with the states S0 at the bottom, S1 high on the left and T1 a little lower on the right, each a thick line with thin lines above it. A straight arrow goes up from S0 to above S1, a wavy one down to S1, "
            "a straight one down from S1 to S0. A dashed arrow goes sideways from S1 to T1, and a thin straight arrow goes down from T1. Six numbers mark what to read: the axis of energy, a state, an arrow of light, a wavy arrow, "
            "the dashed arrow and the empty place on the map.")
def draw(c):
    page(c, FULL, H)
    rungs = (0.28, 0.55, 0.8)
    c.arrow((0.35, 0.5), (0.35, 7.9), color=INK, width=1.1)
    words(c, 0.5, 8.0, "energy", pos="right")
    state(c, 1.2, 6.5, 0.95, "", rungs=rungs)
    state(c, 1.2, 4.0, 5.9, "", rungs=rungs)
    state(c, 4.75, 6.5, 4.7, "", color=STAR, rungs=(0.3, 0.6, 0.9, 1.2))
    words(c, 1.05, 0.95, "S$_0$", pos="left")
    words(c, 1.05, 5.9, "S$_1$", pos="left")
    words(c, 6.6, 4.7, "T$_1$", pos="right", color=STAR)
    light(c, (1.7, 0.95), (1.7, 6.7), color=SHINE, width=2.4)
    wavy(c, (2.3, 6.7), (2.3, 5.95), color=HEAT, turns=2, width=1.5)
    light(c, (2.95, 5.9), (2.95, 1.0), color=GLOW, width=2.4)
    turn(c, (4.0, 5.9), (4.75, 5.9), color=STAR, width=2.0)
    light(c, (5.35, 4.7), (5.35, 1.0), color=STAR, width=1.2)
    spots = ((0.35, 4.0), (3.6, 5.9), (1.7, 3.4), (2.68, 6.45), (4.38, 6.25), (4.1, 3.2))
    v = 7.95
    for k, ((ink, texts), p) in enumerate(zip(STEPS, spots, strict=True)):
        for q in (p, (7.75, v)):
            c.circle(q, 0.2, fill=ink, color="white", width=0.8)
            c.text(q, rf"\textbf{{{k + 1}}}", size="tiny", color="white", gap=0)
        for j, t in enumerate(texts):
            words(c, 8.1, v - 0.42 * j, t, pos="right", size="small")
        v -= 0.42 * len(texts) + 0.42
    words(c, 8.1, 1.05, "S$_0$, S$_1$: all spins in pairs", pos="right", size="small", color=GREY)
    words(c, 8.1, 0.6, "T$_1$: two spins point the same way", pos="right", size="small", color=GREY)
