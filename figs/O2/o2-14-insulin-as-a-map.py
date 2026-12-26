"""O2, Chapter 14, fig:ser-insulin-map. The 51 units of insulin from cattle with their three bridges. The order: refs/uniprotinsulin2026.yaml."""

from _o2_14 import CENTRE, IN, NOTE, OUT, page, unit, words

from chb.figlib import FULL, figure

H = 2.05
A, B = "GIVEQCCASVCSLYQLENYCN", "FVNQHLCGSHLVEALYLVCGERGFFYTPKA"
STEP, LEFT = 0.408, 0.62


@figure("o2-14-insulin-as-a-map", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Insulin from cattle as two rows of circles with letters. The upper chain has 21 units and the lower one 30. The four sulfur units of the upper chain and the two of the "
            "lower one are brown. Two lines join the chains, from unit 7 to unit 7 and from unit 20 to unit 19. A third line makes a loop in the upper chain, from unit 6 to unit 11. "
            "Both chains begin with the N end on the left.")
def two(c):
    page(c, FULL, H)
    assert (len(A), len(B), A.count("C"), B.count("C")) == (21, 30, 4, 2)

    def a(k):
        return LEFT + STEP * (k - 0.5), 3.25

    def b(k):
        return LEFT + STEP * (k - 0.5), 1.45

    for p, q in ((a(7), b(7)), (a(20), b(19))):
        c.path([p, q], color=NOTE, width=2.2)
    x0, x1, y = a(6)[0], a(11)[0], a(6)[1]
    c.path([(x0, y), (x0, y + 0.62), (x1, y + 0.62), (x1, y)], color=NOTE, width=2.2)
    for row, at in ((A, a), (B, b)):
        c.path([at(1), at(len(row))], color="muted", width=1.4)
        for k, t in enumerate(row, 1):
            unit(c, *at(k), t, NOTE if t == "C" else CENTRE, r=0.19, k=0.55 if t == "C" else 0.86)
        words(c, 0.27, at(1)[1], "N", IN)
        words(c, at(len(row))[0] + 0.38, at(1)[1], "C", OUT)
    words(c, a(10)[0], 2.77, "10", "muted")
    words(c, a(20)[0], 3.72, "20", "muted")
    for k in (10, 20, 30):
        words(c, b(k)[0], 0.95, str(k), "muted")
    words(c, 11.6, 3.25, "short chain, 21")
    words(c, 6.73, 0.35, "long chain, 30 units. Bridges of two sulfur atoms in brown")
    words(c, (x0 + x1) / 2, y + 0.95, "loop", NOTE)
