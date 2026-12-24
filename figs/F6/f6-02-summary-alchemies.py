"""F6, Chapter 2, fig:alc-summary. Work, test, name, hope, and what stayed, with a question under each."""

from _f6_02 import FULL, GOLD, GREY, INK, KINDS, SLIP, SOURCE, TODAY, WATER, card, figure, glass, mark, page, ring, say

PARTS = (("work", SOURCE, ["What did they", "do all day?"]), ("test", "#8A6A12", ["What can this", "test not see?"]), ("name", "#475569", ["Who quotes it,", "and when?"]),
         ("hope", "#7C3AED", ["Which result", "would end it?"]), ("what stayed", TODAY, ["Where do I", "meet it again?"]))


@figure("f6-02-summary-alchemies", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Five fields. Work, with four marks for craft, medicine, hope and business: what did they do all day? Test, a ring in water: what can this test not see? Name, a book with a question mark: who quotes it, and when? "
            "Hope, a chain with a broken link: which result would end it? What stayed, a flask: where do I meet it again?")
def summary(c):
    page(c, FULL, 2.0)
    for k, (name, colour, ask) in enumerate(PARTS):
        x0 = 0.05 + 2.69 * k
        x = x0 + 1.29
        card(c, x0, 0.1, x0 + 2.58, 4.9, colour, 0.94, 1.1)
        say(c, x, 4.45, r"\textbf{" + name + "}", color=colour)
        say(c, x, 1.05, ask)
        if k == 0:
            for i, kind in enumerate(KINDS):
                mark(c, x - 0.45 + 0.9 * (i % 2), 3.35 - 0.85 * (i // 2), kind, 0.28)
        elif k == 1:
            glass(c, x, 1.95, 1.4, 1.8, 1.35, WATER)
            c.segment((x, 4.05), (x, 3.0), color=GREY, width=0.9)
            ring(c, x, 2.65, 0.4, GOLD)
        elif k == 2:
            c.polygon([(x - 0.65, 1.95), (x + 0.65, 1.95), (x + 0.65, 3.75), (x - 0.65, 3.75)], color="#7C5A3A", fill="#EBDCC5", width=1.1)
            say(c, x, 2.85, "?", size="large", color=SLIP)
        elif k == 3:
            for i, col in enumerate((TODAY, SLIP, GREY)):
                y = 3.6 - 0.62 * i
                c.rounded_rect(x - 0.24, y - 0.38, x + 0.24, y + 0.38, 0.22, color=col, width=2.4)
            c.polygon([(x + 0.1, 2.88), (x + 0.4, 2.88), (x + 0.4, 3.08), (x + 0.1, 3.08)], color=None, fill="#F6F1FE")
        else:
            c.polygon([(x - 0.13, 3.75), (x + 0.13, 3.75), (x + 0.13, 3.15), (x + 0.62, 2.0), (x - 0.62, 2.0), (x - 0.13, 3.15)], color=INK, fill="white", width=1.1)
            c.polygon([(x + 0.42, 2.47), (x + 0.6, 2.04), (x - 0.6, 2.04), (x - 0.42, 2.47)], color=None, fill="#9CC3E5")
