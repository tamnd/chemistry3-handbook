"""F6, Chapter 6, fig:atw-error. Two roads: a better analysis on the left, another formula on the right."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, TODAY, W, card, ch, figure, group, page, say


LEFT = (("5.5", "1803, analysis of others"), ("7", "1808, a better analysis"), ("7.94", "today, the best"))


@figure("f6-06-error-ho-was-a-slip", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two frames. Left, better weighing: three steps up, 5.5, then 7, then 7.94, and water stays HO at all of them. Right, "
            "another formula: HO with 1 and 8, an arrow, and H2O with 1, 16 and 1. Between the frames stands: no way over.")
def error_ho_was_a_slip(c):
    page(c, FULL, 2.95)
    a, b = 6.15, 7.3
    card(c, 0.05, 0.05, a, 7.4, SOURCE)
    card(c, b, 0.05, W - 0.05, 7.4, SLIP)
    say(c, 3.1, 6.95, r"\textbf{weigh better}", color=SOURCE, size="normalsize")
    say(c, (b + W) / 2, 6.95, r"\textbf{count differently}", color=SLIP, size="normalsize")
    for k, (n, words) in enumerate(LEFT):
        x, y = 0.45 + 1.15 * k, 1.5 + 1.5 * k
        c.path([(x, y), (x + 1.15, y), (x + 1.15, y + (1.5 if k < 2 else 0))], color=INK, width=1.8)
        say(c, x + 0.45, y + 0.42, rf"\textbf{{{n}}}", color=TODAY if k == 2 else SOURCE, size="normalsize")
        say(c, x + 1.3, y + 0.03, words, pos="right")
    say(c, 3.1, 0.6, "water is " + ch("HO") + " on each step", color=INK)
    x = (b + W) / 2
    group(c, x, 5.35, ["H", "O"], 0.5, ["1", "8"], size="normalsize")
    c.arrow((x, 4.6), (x, 3.3), color=INK, width=1.8)
    say(c, x + 0.25, 3.95, ["one more", "hydrogen"], pos="right")
    group(c, x, 2.4, ["H", "O", "H"], 0.5, ["1", "16", "1"], size="normalsize")
    say(c, x, 1.4, "8 to 1 on the balance, both times", color=INK)
    say(c, x, 0.6, "from 8 to 16 in one jump", color=INK)
    say(c, (a + b) / 2, 4.5, ["no", "way", "over"], color=GREY)
