"""F6, Chapter 10, fig:dye-letters. The letters of Perkin's plan as squares: both sides have the same number, and how they hang together is not known."""

from _f6_10 import FULL, GREY, INK, SLIP, SOURCE, box, figure, page, rect, say, tint

LEFT = {"C": 2 * 10, "H": 2 * 13, "N": 2 * 1, "O": 3}
RIGHT, WATER = {"C": 20, "H": 24, "N": 2, "O": 2}, {"H": 2, "O": 1}
assert all(LEFT[s] == RIGHT[s] + WATER.get(s, 0) for s in LEFT)
COLOUR = {"C": INK, "H": "#9CA3AF", "N": SOURCE, "O": "#DC2626"}
S = 0.2


@figure("f6-10-letters-do-not-make-it", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left: what goes in on paper, two C10H13N and three O. Right: what should come out, C20H24N2O2 and H2O. Under both stand rows of small squares: 20 C, 26 H, 2 N, 3 O on each side; on the right three squares belong to water. "
            "Below them two dashed grey fields with question marks: how the letters hang together, not known in 1856.")
def letters(c):
    page(c, FULL, 2.6)
    say(c, 3.6, 6.25, "what goes in, on paper", color=GREY)
    say(c, 10.35, 6.25, "what should come out", color=GREY)
    say(c, 3.6, 5.65, r"$2\,\mathrm{C_{10}H_{13}N} + 3\,\mathrm{O}$", size="normalsize")
    say(c, 10.35, 5.65, r"$\mathrm{C_{20}H_{24}N_2O_2} + \mathrm{H_2O}$", size="normalsize")
    c.arrow((6.35, 5.65), (7.25, 5.65), color=INK, width=1.5)
    for k, s in enumerate(LEFT):
        y = 4.95 - 0.5 * k
        for x0, main, more in ((0.75, LEFT[s], 0), (7.5, RIGHT[s], WATER.get(s, 0))):
            say(c, x0 - 0.25, y, s, color=COLOUR[s] if s != "H" else GREY, size="small")
            for n in range(main + more):
                x = x0 + 0.05 + S * n
                rect(c, x, y - 0.12, x + S * 0.8, y + 0.12, COLOUR[s], tint(COLOUR[s], 0.35) if n < main else "white", 0.8)
            say(c, x0 + 0.2 + S * (main + more), y, str(main + more), pos="right")
    say(c, 13.3, 2.95, "white: in the water", pos="left", color=GREY)
    for x, words in ((0.4, "what he had"), (7.2, "quinine")):
        box(c, x, 0.15, x + 5.95, 2.4, GREY, "white", 1.2, "dashed")
        say(c, x + 0.3, 1.25, [r"{\Huge ?}"], pos="right", color=GREY)
        say(c, x + 1.3, 1.75, [words + ":", "how the letters hang together,", "nobody knew in 1856"], pos="right", color=GREY)
    say(c, 6.78, 1.25, r"$\neq$", color=SLIP, size="Large")
