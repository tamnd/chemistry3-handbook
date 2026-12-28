"""Q2, Chapter 3, fig:bas-summary. Count, letter, rung, limit."""
from _q2_03 import FULL, GOOD, HYBRID, INK, STRUT, WAVE, card, computed, figure, lines, lobes, page, tint


@figure("q2-03-summary-ladder", size=(FULL, 2.0), kind="drawing",
        alt="Four panels. Count: a list 3s2p1d makes 14 functions. Letter: a star lets the cloud lean, a plus lets it reach far. Rung: one step higher in the same family, and see how far your number moves. Limit: two rungs on a line lead to the end, and the end of the method is not the measured value.")
def summary(c):
    page(c, FULL, 2.0)
    for k, (head, col) in enumerate((("count", INK), ("letter", GOOD), ("rung", HYBRID), ("limit", WAVE))):
        x = 0.05 + 3.38 * k
        card(c, x, 0.1, x + 3.2, 4.98, color=col, fill=tint(col, 0.95), width=1.0)
        c.text((x + 1.6, 4.55), STRUT + head, size="large", color=col)
    for x, k in ((0.65, "s"), (1.65, "p"), (2.65, "d")):
        lobes(c, x, 3.25, k, 0.45)
    lines(c, 1.65, 2.05, "3s2p1d:", "3 + 6 + 5", "= 14 functions", step=0.55)
    c.circle((5.03, 3.25), 0.55, color="muted", width=0.9, dash="dashed")
    c.circle((5.23, 3.25), 0.55, color=GOOD, fill=tint(GOOD, 0.6), width=1.1)
    lines(c, 5.03, 2.05, "star, p: it can lean", "plus, aug: it can", "reach far", step=0.55)
    for i, y in enumerate((2.75, 3.1, 3.45, 3.8)):
        c.segment((7.85, y), (9.1, y), color=HYBRID, width=1.6 if i < 3 else 0.8, dash="solid" if i < 3 else "dashed")
    c.segment((7.85, 2.55), (7.85, 3.95), color=HYBRID, width=1.8)
    c.segment((9.1, 2.55), (9.1, 3.95), color=HYBRID, width=1.8)
    lines(c, 8.42, 2.05, "one more rung:", "how far does your", "number move?", step=0.55)
    c.arrow((10.6, 2.55), (13.1, 2.55), color="muted", width=0.8)
    c.segment((10.8, 2.85), (12.9, 3.95), color=WAVE, width=1.0, dash="dashed")
    c.point((10.8, 2.85), color=WAVE, r=3)
    for x in (11.55, 12.45):
        computed(c, (x, 2.85 + (x - 10.8) * 1.1 / 2.1), WAVE, r=3)
    lines(c, 11.8, 2.05, "two rungs show", "the end of the", "method, no more", step=0.55)
