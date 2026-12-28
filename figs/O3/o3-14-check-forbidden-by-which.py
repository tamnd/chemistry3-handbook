"""O3, Chapter 14: check forbidden by which."""

from _o3_14_draw import FULL, page, card, GREY, figure


@figure("o3-14-check-forbidden-by-which", size=(FULL, 0.95), aspect="auto", kind="drawing",
        alt="Five cards with results. 1: two lines for C1 and C2 at 10 K. 2: with one heavy hydrogen a gap below 10 ppm. 3: "
            "one line at minus 100 degrees Celsius. 4: one hand goes in, no hand comes out. 5: the exo ester is faster than "
            "the endo ester.")
def check_forbidden_by_which(c):
    page(c, FULL, 0.95)
    for k, t in enumerate((["C1 and C2", "give two lines", "at 10 K"], ["one heavy", "hydrogen: a gap", "below 10 ppm"], ["C1 and C2", "give one line", "at −100 °C"], ["one hand in,", "no hand out"], [r"the \textit{exo} ester", "is faster than", r"the \textit{endo} ester"])):
        card(c, 0.1 + 2.67 * k, 2.25, 2.52, 2.1, str(k + 1), t, GREY)
