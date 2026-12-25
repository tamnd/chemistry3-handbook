"""F6, Chapter 4, fig:phg-check-stay. A balance that is not at rest, with the words stay and go, and three empty cards."""

from _f6_04 import CREAM, FULL, GREY, SOURCE, W, WOOD, balance, box, figure, page, say


@figure("f6-04-check-stay-or-go", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A balance with the word stay on the left pan and the word go on the right pan; the right pan is a little lower. Under "
            "it lie three empty cards with the words: a fact that makes me stay, a fact that makes me go, an experiment for which I "
            "wait.")
def check_stay_or_go(c):
    page(c, FULL, 2.35)
    a, b = balance(c, W / 2, 2.35, 3.0, tip=-0.22, h=3.1)
    for (x, y), word in ((a, "stay"), (b, "go")):
        say(c, x, y + 0.28, rf"\textbf{{{word}}}", size="large", color=SOURCE)
    for k, words in enumerate((["a fact that makes", "me stay"], ["a fact that makes", "me go"], ["an experiment for", "which I wait"])):
        x = 2.28 + 4.45 * k
        box(c, x - 2.1, 0.1, x + 2.1, 1.95, CREAM, WOOD, 1.0)
        say(c, x, 1.6, words, lead=0.42, color=GREY)
        for v in (0.4, 0.75):
            c.segment((x - 1.8, v), (x + 1.8, v), color=GREY, width=0.6, dash="dotted")
