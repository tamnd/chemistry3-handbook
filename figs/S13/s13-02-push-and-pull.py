"""S13, Chapter 2, fig:foi-push-and-pull. Three pairs of charges with the arrows of their forces, and a pair at half the
distance with arrows four times as long."""

from _s13 import electron, page, proton

from chb.figlib import FULL, figure

NEAR, FAR = 0.42, 1.68            # cm, the arrows at half and at the whole distance
assert abs(NEAR * 2 ** 2 - FAR) < 1e-9


@figure("s13-02-push-and-pull", size=(FULL, 1.0), kind="drawing",
        alt="Three pairs of charges. Plus and plus push each other away. Plus and minus pull each other. Plus and plus at half "
            "the distance push four times as hard, and the arrows are four times as long.")
def push_and_pull(c):
    page(c, FULL, 1.0)
    y = 1.5
    for x, d, kind, long, words in ((2.0, 0.8, "push", NEAR, "equal kinds push"), (5.9, 0.8, "pull", NEAR, "different kinds pull"),
                                    (10.75, 0.4, "push", FAR, "half as far: four times the push")):
        proton(c, x - d, y, 0.2)
        (electron if kind == "pull" else proton)(c, x + d, y, 0.2)
        for s in (-1, 1):
            a = x + s * d + (0.27 * s if kind == "push" else -0.27 * s)
            c.arrow((a, y), (a + (long if kind == "push" else -long) * s, y), color="ink", width=1.3)
        c.text((x, 0.85), words, pos="below", gap=3)
