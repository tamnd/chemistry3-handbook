"""F6, Chapter 4, fig:phg-candle. The candle under a glass as the speaker of 1773 sees it: the air fills with phlogiston."""

from _f6_04 import FULL, INK, WOOD, bell, candle, figure, marks, math, page, say


@figure("f6-04-candle-in-a-bell", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two glass bells with a candle. On the left a few grey marks go up from the flame, and there is room between them. On "
            "the right the whole bell is full of grey marks, the candle is as long as before and has gone out.")
def candle_in_a_bell(c):
    page(c, FULL, 2.45)
    for x, name, words, lit in ((3.3, "the air has room", "Phlogiston leaves the wax.", True), (10.1, "the air is full", "The flame is out. There is wax left.", False)):
        c.segment((x - 2.7, 1.2), (x + 2.7, 1.2), color=WOOD, width=2.2)
        bell(c, x - 1.75, x + 1.75, 1.22, 3.9)
        say(c, x, 5.8, rf"\textbf{{{name}}}", size="normalsize")
        say(c, x, 0.6, words, size="normalsize")
        candle(c, x, 1.24, 1.35, 0.42, lit=lit, f=0.8)
        if lit:
            marks(c, [(x + 0.05, 3.65), (x - 0.25, 3.95), (x + 0.32, 4.1), (x - 0.05, 4.4), (x + 0.6, 3.75)])
        else:
            marks(c, [(x - 1.4 + 0.4 * i + (0.2 if j % 2 else 0), 1.5 + 0.38 * j) for j in range(9) for i in range(8)
                      if abs(-1.4 + 0.4 * i + (0.2 if j % 2 else 0)) < min(1.55, 1.72 * math.sqrt(max(0, 1 - ((1.5 + 0.38 * j - 3.4) / 1.7) ** 2)) if j > 5 else 1.55)
                      and not (abs(-1.4 + 0.4 * i + (0.2 if j % 2 else 0)) < 0.34 and 1.5 + 0.38 * j < 3.7)])
    c.arrow((5.95, 3.2), (7.4, 3.2), color=INK, width=1.8)
