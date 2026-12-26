"""M1, Chapter 2, fig:gnt-check-method. Three samples for the check."""

from _m1_02 import FULL, SOFT, bold, figure, frame, page, say, snake

CARDS = [(8, "2000 g/mol", "5 g of it"), (20, "50,000 g/mol", "10 g of it"), (54, "400,000 g/mol", "10 g of it")]


@figure("m1-02-check-which-method", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Three cards with a drawn chain: a short one with 2000 grams per mole and 5 grams of the sample, a longer one with 50,000, and a very long one with 400,000 grams per mole, with 10 grams each.")
def check(c):
    page(c, FULL, 1.75)
    for k, (n, mass, much) in enumerate(CARDS):
        x = 0.1 + 4.47 * k
        frame(c, x, 0.15, x + 4.32, 4.3, SOFT, "white", 1.0)
        say(c, x + 0.25, 3.9, bold(str(k + 1)), pos="right", size="small")
        across = min(n, 10)
        snake(c, x + 2.16 - 0.15 * (across - 1), 3.35 if n > 20 else 2.6, n, across, 0.3, 0.32, 0.085)
        say(c, x + 2.16, 1.1, [bold(mass), much])
