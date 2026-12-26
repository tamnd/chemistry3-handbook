"""P5, Chapter 1, fig:wlt-balance-of-einstein. Three streams between two levels, for x = ln 2."""

from _p5_01 import FULL, JUMP, SHAKE, TURN, figure, math, page, say, says, tint

H = 2.7
X = math.log(2)
ABOVE, FREE = math.exp(-X), 1.0                                     # molecules above for each one below, and the stream that falls by itself in this measure


def stream(c, x, y0, y1, wide, colour):
    """A broad arrow from the height y0 to y1."""
    s = 1 if y1 > y0 else -1
    neck, w = y1 - s * 0.6, wide / 2
    c.polygon([(x - w, y0), (x + w, y0), (x + w, neck), (x + w + 0.22, neck), (x, y1), (x - w - 0.22, neck), (x - w, neck)], color=colour, width=0.8, fill=tint(colour, 0.6))


@figure("p5-01-balance-of-einstein", size=(FULL, H), kind="drawing",
        alt="Two levels in a box at one temperature. One broad arrow goes up. Two arrows go down, each with half its width: one for molecules that fall by themselves and one for those that are called. As many go up as come down.")
def draw(c):
    page(c, FULL, H)
    called = FREE / math.expm1(X)
    up = called / ABOVE * ABOVE + FREE                              # what goes up is what comes down
    assert abs(called - 1) < 1e-12 and abs(up - 2) < 1e-12
    low, high = 1.2, 5.3
    c.rounded_rect(0.3, 0.35, 13.3, 6.4, 0.2, color="muted", width=1.1)
    for y, words in ((low, "2 molecules"), (high, "1 molecule")):
        c.segment((2.9, y), (12.9, y), width=1.6)
        say(c, 2.8, y, words, pos="left")
    for x, a, b, wide, colour, words in ((4.0, low, high, 0.6 * up, SHAKE, "taken up"), (7.1, high, low, 0.6 * FREE, TURN, "by itself"), (10.2, high, low, 0.6 * called, JUMP, "called")):
        stream(c, x, a + (0.08 if b > a else -0.08), b - (0.08 if b > a else -0.08), wide, colour)
        say(c, x + wide / 2 + 0.3, 3.25, words, color=colour)
    say(c, 0.5, 6.0, "one temperature", color="mutedtext")
    says(c, 13.1, 6.0, r"computed")
    say(c, 0.5, 3.25, r"$x = \ln 2$", size="normalsize")
