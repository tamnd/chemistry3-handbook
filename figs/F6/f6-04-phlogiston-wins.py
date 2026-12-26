"""F6, Chapter 4, fig:phg-wins. Eight facts as tiles, all turned: the reasons with phlogiston at the left, those without it at the right. The still picture of the moving figure phg-phlogiston-wins."""

from _f6_04 import FULL, GREY, SLIP, SOURCE, W, figure, page, plant, say, tint

TILES = (("the log", "It leaves the wood.", "Fire drives out what can fly."), ("the charcoal", "It leaves the coal.", "Coal is dried smoke."),
         ("the candle", "It has filled the air.", "Closed air loses its spring."), ("the mouse", "It has filled the air.", "Bad vapours kill it."),
         ("the mint", "It goes into the plant.", "Green things sweeten air."), ("the calx", "It leaves the metal.", "Parts of fire stick to it."),
         ("the ore", "It comes into the earth.", "Coal keeps heat together."), ("the sulfur", "It goes out and comes in.", "Sulfur hides in the acid."))
assert len({other for _, _, other in TILES}) == len(TILES) == 8


@figure("f6-04-phlogiston-wins", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Eight tiles in two columns of four each have two halves. In the left half stands the reason with phlogiston, always "
            "the same idea. In the right half stands a reason without it, each time another one. Under the tiles stands: with "
            "phlogiston one idea, without it eight ideas.")
def phlogiston_wins(c):
    page(c, FULL, 3.4)
    say(c, 0.75, 8.25, r"\textbf{the fact}", pos="right")
    say(c, 4.55, 8.25, r"\textbf{with phlogiston}", pos="right", color=SOURCE)
    say(c, 9.0, 8.25, r"\textbf{without it, in 1773}", pos="right", color=SLIP)
    for k, (fact, one, other) in enumerate(TILES):
        y = 7.45 - 0.83 * k
        c.rounded_rect(0.1, y - 0.36, 4.2, y + 0.36, 0.08, color=GREY, width=0.8, fill=tint(GREY, 0.92))
        c.rounded_rect(4.35, y - 0.36, 8.65, y + 0.36, 0.08, color=SOURCE, width=0.8, fill=tint(SOURCE, 0.92))
        c.rounded_rect(8.8, y - 0.36, W - 0.1, y + 0.36, 0.08, color=SLIP, width=0.8, fill=tint(SLIP, 0.9))
        say(c, 0.28, y, f"{k + 1}  {fact}", pos="right")
        say(c, 4.5, y, one, pos="right")
        say(c, 8.95, y, other, pos="right")
    say(c, 6.5, 0.6, r"\textbf{1 idea}", size="normalsize", color=SOURCE)
    say(c, 11.1, 0.6, rf"\textbf{{{len(TILES)} ideas}}", size="normalsize", color=SLIP)
