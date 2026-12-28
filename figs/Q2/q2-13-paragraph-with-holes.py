"""Q2, Chapter 13, fig:aga-holes. The invented paragraph on methods with a numbered mark at each place where a reader must guess."""
from _q2_13 import BAD, FULL, INK, card, figure, lines, page, sign, tint

# the words of each line, with the numbers of the marks that stand behind them
TEXT = (("The shapes of the molecule were optimized.", 1, "from which start?"), ("We used a hybrid functional with a good basis.", 2, "which ones?"),
        ("Dispersion was included.", 3, "with which correction?"), ("All shapes are true minima.", 4, "how was it tested?"),
        ("The solvent was described by a continuum.", 5, "which model?"), ("Gibbs energies are given at room temperature.", 6, "293 or 298 K? 1 bar?"),
        ("The starting shapes came from a random search.", 7, "how many? which seed?"), ("The calculations were done with a standard program.", 8, "which version?"),
        ("All settings had their usual values.", 9, "usual in which year?"))


@figure("q2-13-paragraph-with-holes", size=(FULL, 2.7), kind="drawing",
        alt="Nine sentences of a paragraph on methods. At the end of each stands a red disc with a number, and beside it the question that stays open: from which start, which functional and basis, which correction, how tested, which model, which temperature and pressure, how many starts and which seed, which version, usual in which year.")
def chart(c):
    page(c, FULL, 2.7)
    card(c, 0.1, 0.1, 8.75, 6.75, color="muted", fill=tint(INK, 0.97))
    for k, (words, n, ask) in enumerate(TEXT):
        y = 6.35 - 0.73 * k
        lines(c, 0.3, y, words, pos="right")
        sign(c, 8.4, y, str(n))
        lines(c, 9.0, y, ask, pos="right", color=BAD)
