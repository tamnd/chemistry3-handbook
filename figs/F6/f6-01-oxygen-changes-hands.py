"""F6, Chapter 1, fig:fcm-oxygen. Carbon monoxide takes one oxygen atom from copper(II) oxide."""

from _f6_01 import FULL, ch, GREY, SOURCE, figure, page, say

from chb.figlib import particles


def solid(c, x, taken):
    """Two rows of the oxide. taken is the place of the oxygen atom that is gone, or None."""
    for r in range(2):
        for k in range(5):
            copper = (r + k) % 2 == 0
            if (r, k) == taken:
                c.circle((x + 0.72 * k, 1.35 + 0.72 * r), 0.27, color=GREY, width=1.0, dash="dashed")
                continue
            particles.molecule(c, (x + 0.72 * k, 1.35 + 0.72 * r), "Cu" if copper else "O", 0.36 if copper else 0.3)


@figure("f6-01-oxygen-changes-hands", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Three steps. First a molecule of carbon monoxide comes down to a solid of copper and oxygen atoms. Then it touches one oxygen atom in the upper row. "
            "At last it goes away as carbon dioxide with two oxygen atoms, and an empty place is left between the copper atoms.")
def oxygen(c):
    page(c, FULL, 2.3)
    for k, (x, words) in enumerate(((0.55, ch("CO") + " comes"), (5.25, "it takes one oxygen atom"), (9.95, ch("CO2") + " goes, the copper stays"))):
        solid(c, x, (1, 2) if k == 2 else None)
        say(c, x + 1.44, 0.4, words)
        if k:
            c.arrow((x - 1.35, 1.7), (x - 0.5, 1.7), color=GREY, width=1.4)
    particles.molecule(c, (1.99, 4.4), "CO", 0.3, turn=90)
    c.arrow((1.99, 3.7), (1.99, 2.75), color=SOURCE, width=1.5)
    particles.molecule(c, (6.69, 2.62), "C", 0.3)
    particles.molecule(c, (6.69, 3.12), "O", 0.3)
    c.circle((6.69, 2.07), 0.42, color=SOURCE, width=1.8)
    particles.molecule(c, (11.39, 4.55), "CO2", 0.3, turn=20)
    c.arrow((11.39, 2.75), (11.39, 3.75), color=SOURCE, width=1.5)
    say(c, 11.6, 3.2, "with this one", pos="right", color=SOURCE)
