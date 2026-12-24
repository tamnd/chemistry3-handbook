"""F6, Chapter 4, fig:phg-opening. A log and its ash on one balance, a bar of tin and its white powder on the other."""

from _f6_04 import FULL, GREY, METAL, POWDER, WOOD, balance, card, figure, heap, ingot, log, page, say


@figure("f6-04-opening-log-and-tin", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two old balances side by side. On the first one a log on the left pan has sunk and a small heap of ash on the right "
            "pan has risen: the ash is lighter. On the second one a bar of tin on the left pan has risen and a white heap on the "
            "right pan has sunk: the powder is heavier.")
def opening_log_and_tin(c):
    page(c, FULL, 2.55)
    for x, name, words, tip, colour in ((3.4, "the log", "The fire has made it lighter.", 0.5, WOOD), (10.06, "the tin", "The fire has made it heavier.", -0.3, METAL)):
        card(c, x - 3.25, 0.12, x + 3.25, 6.35, colour, k=0.95)
        say(c, x, 5.95, rf"\textbf{{{name}}}", size="normalsize")
        say(c, x, 0.5, words, size="normalsize")
        a, b = balance(c, x, 1.15, 1.95, tip=tip, h=3.75)
        if name == "the log":
            log(c, a[0], a[1] - 0.02, 1.3, 0.5)
            heap(c, b[0], b[1] - 0.02, 0.62, 0.22, GREY)
        else:
            ingot(c, a[0], a[1] - 0.02, 1.1, 0.32)
            heap(c, b[0], b[1] - 0.02, 1.15, 0.62, POWDER, k=0.8)
        say(c, a[0], 1.5, "before", color=GREY)
        say(c, b[0], 1.5, "after", color=GREY)
