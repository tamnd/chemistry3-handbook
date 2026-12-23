"""E1, Chapter 5, fig:tea-ask. Four cups of black tea and what is done to each."""

from _e1_05 import HARD, lemon, lines, mug, page, say

from chb.figlib import FULL, MARK, figure


@figure("e1-05-ask-about-tea", size=(FULL, 1.95), kind="drawing",
        alt="Four cups of black tea. Cup 1 gets a slice of lemon. Cup 2 is stirred once with a spoon. Cup 3 is made with soft water. On cup 4 a foil lies on the tea.")
def ask(c):
    page(c, FULL, 1.95)
    for k, words in enumerate((("a slice", "of lemon"), ("stirred once", "with a spoon"), ("made with", "soft water"), ("a foil lies", "on the tea"))):
        x = 1.4 + 3.4 * k
        s = mug(c, x, 1.45, 1.75, 1.65, 0.78, HARD)
        say(c, x, 4.5, rf"\textbf{{{k + 1}}}")
        lines(c, x, 0.95, words)
        if k == 0:
            lemon(c, (x - 0.15, s - 0.3), 0.38)
        if k == 1:
            c.segment((x - 0.2, 1.85), (x + 0.55, 4.0), color="muted", width=2.4, layer=MARK)
            c.circle((x - 0.24, 1.78), 0.16, color="muted", width=0.8, fill="#D1D5DB")
        if k == 3:
            c.segment((x - 0.82, s + 0.03), (x + 0.82, s + 0.03), color="#94A3B8", width=3.2)
            c.segment((x + 0.82, s + 0.03), (x + 1.15, s + 0.45), color="#94A3B8", width=2.0)
