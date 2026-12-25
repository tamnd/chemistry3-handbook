"""P5, Chapter 8, fig:fcp-bonding-or-not. What the electron did for the bond, and the row that follows, for three ions of N2."""

from _p5_08 import FULL, GREY, JUMP, W, figure, page, say, says, weight

H = 3.05
SIGMA = 3.195                          # pm, the width of the lowest cloud of N2 from its step and its mass
NORMAL = 109.768
ROWS = (("held the bond", "strongly", 117.49, 1.46), ("held the bond", "a little", 111.64, 0.086), ("pushed the atoms", "apart, a little", 107.42, 0.135))


@figure("p5-08-bonding-or-not", size=(FULL, H), kind="drawing",
        alt="A table with three rows. An electron that held the bond strongly: without it the bond of nitrogen is 7.7 picometres longer, and the row is long, with five bands. An electron that held the bond a little: 1.9 picometres longer, one strong band and a small one. An electron that pushed the atoms apart a little: 2.3 picometres shorter, one strong band and a small one.")
def draw(c):
    page(c, FULL, H)
    for x, t in ((0.3, "this electron"), (4.3, "without it the bond"), (8.6, "the row")):
        say(c, x, 7.25, t, color="mutedtext")
    c.segment((0.1, 6.85), (W - 0.1, 6.85), width=0.9)
    for k, (one, two, length, mean) in enumerate(ROWS):
        assert abs(((length - NORMAL) / 2 / SIGMA) ** 2 - mean) < 0.006
        y = 5.8 - 1.95 * k
        say(c, 0.3, y + 0.22, one)
        say(c, 0.3, y - 0.22, two)
        change = length - NORMAL
        say(c, 4.3, y + 0.55, f"gets {'longer' if change > 0 else 'shorter'} by {abs(change):.1f} pm")
        x, s = 4.5, 0.022
        c.segment((x, y), (x + s * NORMAL, y), color=GREY, width=1.6)
        c.segment((x, y - 0.4), (x + s * NORMAL + 6 * s * change, y - 0.4), color=JUMP, width=1.6)
        for yy, end in ((y, x + s * NORMAL), (y - 0.4, x + s * NORMAL + 6 * s * change)):
            for p in (x, end):
                c.circle((p, yy), 0.09, color=GREY if yy == y else JUMP, width=0.5, fill=GREY if yy == y else JUMP)
        c.segment((8.6, y - 0.6), (13.1, y - 0.6), width=0.9)
        for v in range(6):
            w = weight(v, mean)
            if w > 0.002:
                c.segment((8.95 + 0.72 * v, y - 0.6), (8.95 + 0.72 * v, y - 0.6 + 1.2 * w), color=JUMP, width=4)
            if w > 0.01:
                say(c, 8.95 + 0.72 * v, y - 0.6 + 1.2 * w + 0.2, f"{w:.2f}", pos="center", size="footnotesize")
        if k < 2:
            c.segment((0.1, y - 0.98), (W - 0.1, y - 0.98), color="light", width=0.7)
    say(c, 0.3, 0.3, "The change of the bond is drawn six times too large.", color="mutedtext")
    says(c, W - 0.2, 0.3, "computed weights")
