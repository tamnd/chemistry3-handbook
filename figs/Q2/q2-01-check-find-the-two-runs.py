"""Q2, Chapter 1, fig:pln-find-runs. Three questions with two empty places each."""
from _q2_01 import FULL, HYBRID, STRUT, card, figure, lines, page


@figure("q2-01-check-find-the-two-runs", size=(FULL, 2.4), kind="drawing",
        alt="Three rows with a question on the left and two empty dashed boxes with a minus sign between them on the right. A, does ethene give heat when it takes up hydrogen? "
            "B, which shape of butane lies lower? C, how strongly do two water molecules hold each other?")
def runs(c):
    page(c, FULL, 2.4)
    for i, (key, *words) in enumerate((("A", "Does ethene give heat", "when it takes up hydrogen?"), ("B", "Which shape of butane", "lies lower?"),
                                       ("C", "How strongly do two water", "molecules hold each other?"))):
        y = 5.05 - 2.0 * i
        c.text((0.4, y), STRUT + key, color=HYBRID)
        lines(c, 0.85, y + 0.21, *words, pos="right")
        for j in (0, 1):
            x = 6.3 + 3.75 * j
            card(c, x, y - 0.75, x + 3.2, y + 0.75, color=HYBRID, dash="dashed", width=0.9)
            c.text((x + 1.6, y), STRUT + ("one side", "the other side")[j], color="muted")
        c.segment((9.65, y), (9.9, y), color="ink", width=1.8)
