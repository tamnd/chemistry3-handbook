from _p8_04 import EDGE, FULL, HEAD, MARK, acid, figure, page, pool, words

COLOURS = "real"
S = 2.05                                                     # cm for each nanometre


@figure("p8-04-problem-four-molecules", size=(FULL, 2.55), kind="particles",
        alt="Four molecules on water with their heads down. A has one straight chain. B has one chain with a bend in its middle. C has three "
            "straight chains on one wide head. D has three chains on one wide head, each with a bend in its middle.")
def four(c):
    page(c, FULL, 2.55)
    y = 1.2
    pool(c, 0.2, 0.2, 13.26, y)
    for x, chains, kink, name in ((1.9, 1, 0, "A"), (4.5, 1, 1, "B"), (7.4, 3, 0, "C"), (10.7, 3, 1, "D")):
        for k in range(chains):
            q = x + (0 if chains == 1 else (0.98 if not kink else 1.22) * (k - 1))
            acid(c, (q, y), 90 if not kink else 72, 18, S, kink=36 if kink else 0, width=1.6, r=0.12)
        if chains == 3:
            d = 0.98 if not kink else 1.22
            c.segment((x - d, y), (x + d, y), color=HEAD, width=7, layer=MARK)
        words(c, x, 0.62, name, colour=EDGE)
