"""M1, Chapter 3, fig:avg-problem-three-crowds. Three crowds with six chains and 24 beads each."""

from _m1_03 import FULL, GREY, MASS, NUM, THREE, bold, figure, frame, page, say, straight, tint

CROWDS = [("A", (4,) * 6, NUM), ("B", (3, 4, 4, 4, 4, 5), THREE), ("C", (1, 1, 2, 2, 3, 15), MASS)]
assert all(len(n) == 6 and sum(n) == 24 for _, n, _ in CROWDS)


@figure("m1-03-problem-three-crowds", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Three boxes with six chains of beads each. In A every chain has four beads. In B the chains have 3, 4, 4, 4, 4 and 5 beads. In C they have 1, 1, 2, 2, 3 and 15 beads. One bead is 5 kilograms per mole.")
def crowds(c):
    page(c, FULL, 2.1)
    x = 0.1
    for (name, chains, ink), wide in zip(CROWDS, (3.4, 3.9, 5.7), strict=True):
        frame(c, x, 0.65, x + wide, 5.2, GREY)
        say(c, x + 0.3, 4.8, bold(name), color=ink)
        for k, n in enumerate(chains):
            straight(c, x + 0.75, 4.8 - 0.72 * k, n, 0.335 if name == "C" else 0.5, 0.13 if name == "C" else 0.16, ink)
        x += wide + 0.1
    c.circle((0.3, 0.28), 0.14, n=24, color=GREY, fill=tint(GREY, 0.6), width=0.9)
    say(c, 0.6, 0.28, "one bead: 5 kg/mol, in all three crowds", pos="right", color=GREY)
