"""F6, Chapter 6, fig:atw-opening. Five balances: an atom of oxygen against atoms of hydrogen, with the weights of 1803, 1808, 1815, 1811 and today."""

from _f6_06 import ATOM, FULL, GREY, INK, SOURCE, TODAY, balance, ball, figure, math, page, say, tint


FIVE = ((5.5, "Dalton", "1803", SOURCE), (7, "Dalton", "1808", SOURCE), (8, "Prout", "1815", SOURCE), (15, "Avogadro", "1811", SOURCE), (16, "our tables", "today", TODAY))
R = 0.105


def pile(c, x, low, n):
    """n atoms of hydrogen on a pan, at most four in a row; the last one can be a half."""
    for k in range(int(n)):
        c.circle((x + (k % 4 - 1.5) * 2 * R, low + R + (k // 4) * 2 * R), R, n=24, color=ATOM["H"], fill=tint(ATOM["H"], 0.5), width=0.8)
    if n % 1:
        k = int(n)
        p, q = x + (k % 4 - 1.5) * 2 * R, low + R + (k // 4) * 2 * R
        c.polygon([(p - R * math.cos(math.pi * j / 20), q - R * math.sin(math.pi * j / 20)) for j in range(21)], color=ATOM["H"], fill=tint(ATOM["H"], 0.5), width=0.8)


@figure("f6-06-opening-five-numbers", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Five balances at rest. On each left pan lies one atom of oxygen, on the right pan a pile of small atoms of hydrogen. "
            "Under them stand the numbers 5.5, Dalton 1803; 7, Dalton 1808; 8, Prout 1815; 15, Avogadro 1811; and 16, our tables "
            "today. A line under the first three says that the analysis got better. Between 8 and 15 stands a question mark.")
def opening_five_numbers(c):
    page(c, FULL, 2.6)
    places = (1.25, 3.75, 6.25, 9.65, 12.15)
    for x, (n, who, year, colour) in zip(places, FIVE, strict=True):
        left, right = balance(c, x, 2.75, 0.62, h=2.2)
        ball(c, left[0], left[1] + 0.24, "O", 0.24)
        pile(c, right[0], right[1], n)
        say(c, x, 2.2, rf"\textbf{{{n:g}}}", color=colour, size="Large")
        say(c, x, 1.6, [who, year], color=colour)
    c.path([(0.3, 0.9), (0.3, 0.76), (7.2, 0.76), (7.2, 0.9)], color=GREY, width=1.0)
    say(c, 3.75, 0.38, "here the analysis got better", color=INK)
    say(c, 7.95, 3.6, "?", color=GREY, size="Huge")
    say(c, 7.95, 1.75, ["and what", "happened", "here?"], color=INK)
    say(c, 6.73, 6.25, "one atom of oxygen on the left, atoms of hydrogen on the right", color=GREY)
