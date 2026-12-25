"""M1, Chapter 3, fig:avg-error-same. The false picture of the label, struck out, and what the label means."""

from _m1_03 import FULL, NUM, RIGHT, WRONG, bold, cross, figure, forty, frame, hook, page, say, thread

CHAINS = forty()[2::5]
assert len(CHAINS) == 8


@figure("m1-03-error-all-the-same", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Left, struck out: eight chains of the same length. Right, with a tick: eight chains of different lengths, two of them long and most of them short.")
def same(c):
    page(c, FULL, 2.35)
    scale = 4.6 / CHAINS[0]
    for x0, ink, words, chains in ((0.15, WRONG, "every chain has the mass of the label", [18_310] * 8), (6.9, RIGHT, "the label is an average of a crowd", CHAINS)):
        frame(c, x0, 0.2, x0 + 6.4, 5.8, ink, width=1.1)
        say(c, x0 + 0.85, 5.25, bold(words), pos="right", color=ink)
        for k, m in enumerate(chains):
            thread(c, x0 + 0.85, 4.45 - 0.52 * k, max(0.15, scale * m), NUM, 1.6, 0.04, 0.3)
    cross(c, 0.6, 5.25, 0.17)
    hook(c, 7.35, 5.25, 0.17)
