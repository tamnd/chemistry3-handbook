"""Q2, Chapter 1, fig:pln-balance. A balance with the same nuclei and electrons on both sides, and one that has no meaning."""
from _q2_01 import BAD, ETHANOL, FULL, GOOD, ethanol, figure, lines, molecule, page, structure


@figure("q2-01-atoms-must-balance", size=(FULL, 2.7), kind="drawing",
        alt="Two balances. The left one is level: dimethyl ether and ethanol, and under each pan 2 C, 6 H, 1 O and 26 electrons. Beside it a green tick. "
            "The right one hangs down on one side: water with 2 H, 1 O and 10 electrons against ethanol with 26 electrons. It is crossed out in red.")
def balance(c):
    page(c, FULL, 2.7)
    ether, water = structure("structures/dimethyl-ether.yaml"), structure("structures/water.yaml")
    for x, tip, pair, words, colour in ((3.35, 0.0, (ether, ETHANOL), (("2 C, 6 H, 1 O", "26 electrons"),) * 2, GOOD),
                                        (10.1, 0.42, (water, ETHANOL), (("2 H, 1 O", "10 electrons"), ("2 C, 6 H, 1 O", "26 electrons")), BAD)):
        c.segment((x, 0.45), (x, 4.9), color="ink", width=1.6)
        c.segment((x - 0.7, 0.45), (x + 0.7, 0.45), color="ink", width=1.6)
        c.segment((x - 1.75, 4.9 + tip), (x + 1.75, 4.9 - tip), color="ink", width=1.6)
        for s, mol, w in zip((-1, 1), pair, words, strict=True):
            px, py = x + 1.75 * s, 4.9 - s * tip
            c.segment((px, py), (px - 0.95, py - 1.95), color="muted", width=0.7)
            c.segment((px, py), (px + 0.95, py - 1.95), color="muted", width=0.7)
            c.segment((px - 1.2, py - 1.95), (px + 1.2, py - 1.95), color="ink", width=1.6)
            molecule(c, mol, turn=15, tilt=15, scale=0.42, at=(px, py - 1.35), xyz=ethanol() if mol is ETHANOL else None)
            lines(c, px, py - 2.4, *w)
        lines(c, x, 6.35, "the zero falls out" if colour == GOOD else "two heaps, no answer", color=colour)
    c.path([(0.5, 6.3), (0.68, 6.08), (1.05, 6.6)], color=GOOD, width=2.2)
    for a, b in (((7.1, 6.1), (7.55, 6.55)), ((7.1, 6.55), (7.55, 6.1))):
        c.segment(a, b, color=BAD, width=2.2)
