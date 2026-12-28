"""O3, Chapter 14: check does it decide."""

from _o3_14_draw import FULL, page, card, GREY, figure


@figure("o3-14-check-does-it-decide", size=(FULL, 0.85), aspect="auto", kind="drawing",
        alt="Four cards with evidence: a factor of 350; the product is exo; one hand goes in and no hand comes out; two "
            "methyl groups on C6 make the endo ester slower.")
def check_does_it_decide(c):
    page(c, FULL, 0.85)
    for k, (n, t) in enumerate((("the factor", [r"\textit{exo} is 350 times", r"as fast as \textit{endo}"]), ("the product", ["99.98 percent of it", r"or more is \textit{exo}"]), ("the lost hand", ["one hand goes in,", "both come out"]), ("the pressure", ["two methyl groups", r"on C6: \textit{endo} slower"]))):
        card(c, 0.1 + 3.34 * k, 2.05, 3.18, 1.85, n, t, GREY, number=str(k + 1))
