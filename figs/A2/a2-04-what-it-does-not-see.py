"""A2, Chapter 4, fig:frg-not-seen. Three pairs that weigh the same, and the witness who can tell them apart."""

from _a2_04 import FULL, GREY, figure, page, put, sign, words

PAIRS = (("Where on the ring?", "1-2-xylene", "1-4-xylene", 106, 0.42), ("Same side?", "z-1-2-dichloroethene", "e-1-2-dichloroethene", 96, 0.55),
         ("Left or right hand?", "butan-2-ol-r", "butan-2-ol-s", 74, 0.55))


@figure("a2-04-what-it-does-not-see", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Three balances in a row, each level. On the first lie 1,2-xylene and 1,4-xylene, both 106. On the second the two "
            "1,2-dichloroethenes, both 96. On the third the two mirror images of butan-2-ol, both 74. Under them stand the witnesses who know: the "
            "carbon and proton spectra, the proton spectrum, and a tool that has a hand.")
def blind(c):
    page(c, FULL, 2.8)
    for k, (question, a, b, whole, bond) in enumerate(PAIRS):
        x = 2.2 + 4.52 * k
        words(c, x, 6.7, question)
        put(c, a, x - 1.12, 5.05, bond)
        put(c, b, x + 1.12, 5.05, bond)
        c.segment((x - 2.0, 3.85), (x + 2.0, 3.85), color=GREY, width=2.0)
        c.polygon([(x, 3.82), (x - 0.32, 3.2), (x + 0.32, 3.2)], color=GREY, width=1.0, fill="#E5E7EB")
        words(c, x - 1.3, 3.5, str(whole))
        words(c, x + 1.3, 3.5, str(whole))
        c.arrow((x, 3.0), (x, 2.4), color=GREY, width=1.0)
        if k:
            c.segment((x - 2.26, 0.4), (x - 2.26, 6.9), color="light", width=0.6)
    sign(c, "carbon", 1.55, 1.9)
    sign(c, "proton", 2.85, 1.9)
    words(c, 2.2, 1.3, "carbon and proton")
    sign(c, "proton", 6.72, 1.9)
    words(c, 6.72, 1.3, "proton")
    for s in (-1, 1):                                                    # two hands: an L and its mirror image
        c.path([(11.24 + 0.4 * s, 2.15), (11.24 + 0.4 * s, 1.7), (11.24 + 0.12 * s, 1.7)], color="ink", width=1.8)
    words(c, 11.24, 1.3, "a tool that has a hand")
    for x, t in ((2.2, "Chapters 6 and 8"), (6.72, "Chapter 8"), (11.24, "Chapter 12")):
        words(c, x, 0.8, t, colour="mutedtext")
