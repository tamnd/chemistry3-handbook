"""F6, Chapter 8, fig:smo-types. Water, alcohol, ether and acetic acid in one pattern."""

from _f6_08 import FULL, GREY, INK, SOURCE, canvas, card, ch, figure, say, tower

FOUR = (("H", "H", "water"), ("C2H5", "H", "alcohol"), ("C2H5", "C2H5", "ether"), ("C2H3O", "H", "acetic acid"))


@figure("f6-08-water-as-a-type", size=(FULL, 1.15), aspect="auto", kind="drawing",
        alt="Four substances in one pattern: two pieces one above the other, a bracket, and the letter O. Water has H and H. Alcohol has C2H5 and H. Ether has C2H5 and C2H5. Acetic acid has C2H3O and H.")
def types(c):
    canvas(c, FULL, 1.15)
    for k, (a, b, name) in enumerate(FOUR):
        x = 1.72 + 3.36 * k
        card(c, x - 1.55, 0.7, x + 1.55, 2.85, GREY, 0.96)
        tower(c, x + 0.35, 1.78, ch(a), ch(b), [INK if p == "H" else SOURCE for p in (a, b)], size="normalsize", d=0.36)
        say(c, x, 0.3, name)
