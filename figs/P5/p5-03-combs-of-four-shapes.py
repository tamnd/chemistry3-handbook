"""P5, Chapter 3, fig:rgd-four-combs. The turning lines of carbon monoxide, ammonia, methane and water, from the JPL catalog."""

from _p5_03 import FULL, JUMP, SHAKE, TURN, WRONG, Frame, base, comb, figure, page, say, says
from _p5_03_lines import CO, H2O, NH3

H = 3.4
ROWS = (("a stick", "carbon monoxide", CO, TURN), ("a top", "ammonia", NH3, SHAKE), ("a ball", "methane", [], WRONG), ("crooked", "water", H2O, JUMP))


@figure("p5-03-combs-of-four-shapes", size=(FULL, H), kind="spectrum",
        alt="Four rows from 0 to 250 waves in a centimetre. Carbon monoxide has an even comb below 110. Ammonia has wider teeth up to 250, each a small group. The row of methane is empty. Water has many lines of different height without order.")
def draw(c):
    page(c, FULL, H)
    for k, (shape, gas, lines, colour) in enumerate(ROWS):
        y = 6.75 - 1.93 * k
        f = Frame(c, (0, 250), (0, 1), (2.9, y, 12.8, y + 1.35))
        base(c, f, "place, cm⁻¹" if k == 3 else "", range(0, 251, 50), numbers=k == 3)
        comb(c, f, [(p, s) for p, s in lines if p < 250], colour, width=1.3)
        say(c, 0.1, y + 0.95, shape, size="normalsize", color=colour)
        say(c, 0.1, y + 0.45, gas, color="mutedtext")
        if not lines:
            say(c, 7.85, y + 0.55, "no lines", pos="center", color=colour, size="normalsize")
    says(c, 13.2, 8.35, "computed from measured lines")
