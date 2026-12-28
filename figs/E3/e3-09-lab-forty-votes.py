"""E3, Chapter 9, fig:nos-forty-votes. The answers of forty invented people."""

from _e3_09 import FINE, FULL, GREY, INK, figure, page, panel, words

ODD = "BBBACCABAACAAAACBAABCCABBBBBCBBACAACCCCC"
SAID = "ABBBACBACACABACCAAAABCBABABBBACAAAACBCBC"


@figure("e3-09-lab-forty-votes", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Forty cards in four rows of ten, numbered from 1 to 40. Each has a large letter for the answer and a small letter for the odd cup. "
            "The answers are given in the table of the lab.")
def votes(c):
    page(c, FULL, 2.45)
    assert len(ODD) == len(SAID) == 40 and sum(a == b for a, b in zip(ODD, SAID, strict=True)) == 20
    for k in range(40):
        x, y = 0.85 + 1.307 * (k % 10), 5.4 - 1.5 * (k // 10)
        panel(c, x - 0.58, y - 0.66, x + 0.58, y + 0.66, GREY, 0.95)
        words(c, x - 0.5, y + 0.42, str(k + 1), "right", "mutedtext", size=FINE)
        words(c, x - 0.08, y - 0.08, r"\Large " + SAID[k], color=INK)
        words(c, x + 0.38, y - 0.42, ODD[k], color="mutedtext", size=FINE)
