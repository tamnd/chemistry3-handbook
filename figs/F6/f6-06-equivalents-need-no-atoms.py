"""F6, Chapter 6, fig:atw-no-atoms. Above a line what the balance gives, under it what one must add before one may say atom."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, W, balance, card, ch, figure, page, say


ABOVE = (["40 parts of copper take up", "10 parts of oxygen."], ["100 parts of common salt have", "60.2 parts of chlorine in them."])
UNDER = (["A particle of water has one", rf"atom of each: {ch('HO')}."], ["An atom of oxygen weighs 7 times", "as much as one of hydrogen."])


@figure("f6-06-equivalents-need-no-atoms", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A line across the picture. Above it, beside a balance, two sentences: 40 parts of copper take up 10 parts of oxygen; "
            "100 parts of common salt have 60.2 parts of chlorine in them. Under it, beside a question mark, two sentences: a "
            "particle of water has one atom of each, HO; an atom of oxygen weighs 7 times as much as one of hydrogen. On the line "
            "stands: here one must add how many atoms are together.")
def equivalents_need_no_atoms(c):
    page(c, FULL, 2.7)
    x0, step = 2.15, 5.7
    balance(c, 1.0, 4.55, 0.68, h=1.7)
    say(c, 1.0, 1.35, "?", color=SLIP, size="Huge")
    for k in range(2):
        a = x0 + step * k
        card(c, a, 4.75, a + 5.5, 6.2, SOURCE)
        say(c, a + 0.3, 5.7, ABOVE[k], pos="right")
        card(c, a, 0.65, a + 5.5, 2.1, SLIP)
        say(c, a + 0.3, 1.6, UNDER[k], pos="right")
    say(c, x0, 6.5, r"\textbf{the balance says}", pos="right", color=SOURCE)
    c.segment((0.05, 3.4), (W - 0.05, 3.4), color=INK, width=1.6)
    say(c, x0, 3.8, "no word of an atom so far", pos="right", color=GREY)
    say(c, x0, 3.0, "here one must add how many atoms are together", pos="right", color=INK)
    say(c, x0, 2.42, r"\textbf{somebody has assumed}", pos="right", color=SLIP)
    c.arrow((W - 1.0, 3.25), (W - 1.0, 2.25), color=SLIP, width=1.8)
