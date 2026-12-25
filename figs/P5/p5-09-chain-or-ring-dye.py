"""P5, Chapter 9, fig:cfl-chain-or-ring. Two kinds of bonds, the same number of electrons, and the band of each chain."""

from _p5_09 import CAROTENE, CYANINES, FULL, JUMP, MARK, POLYENES, Frame, W, axes, bell, colour, curve, figure, page, say, says, square

H = 2.9


@figure("p5-09-chain-or-ring-dye", size=(FULL, H), kind="graph",
        alt="The wavelength of the band against the number of electrons for two families. For chains with short and long bonds by turns it goes from 260 nm at 6 electrons to 369 nm at 12. For dyes with equal bonds it goes from 423 nm to 758 nm. The squares beside the first family are white. Beside the second family they are yellow, purple, blue and nearly white.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (5, 13.6), (200, 800), (1.5, 1.35, W - 3.6, 6.45))
    axes(c, f, (6, 8, 10, 12), (200, 300, 400, 500, 600, 700, 800), y="wavelength of the band, nm")
    for data, tone, dash in (({2 * q: POLYENES[q] for q in (3, 4, 5, 6)}, CAROTENE, "dashed"), (CYANINES, JUMP, "solid")):
        curve(c, f, list(data), list(data.values()), tone, 1.0, dash)
        for n, nm in data.items():
            p = f(n, nm)
            c.circle(p, 0.09, color="ink", fill="ink", width=0.5, layer=MARK)
            square(c, p[0] + 0.55, p[1] - 0.32, colour(10 ** -bell(nm, 90, 1.2)), 0.46)
            say(c, p[0] - 0.12, p[1] + 0.27, f"{nm:.0f}", pos="left", size="footnotesize")
    say(c, W - 3.75, 6.05, "all bonds alike:", color=JUMP)
    say(c, W - 3.75, 5.6, "dyes of Q1", color=JUMP)
    say(c, W - 3.75, 2.85, "short and long", color=CAROTENE)
    say(c, W - 3.75, 2.4, "by turns", color=CAROTENE)
    say(c, 1.5, 0.45, "electrons in the common cloud", color="mutedtext")
    says(c, W - 0.3, 0.45, "measured dots, computed colours")
