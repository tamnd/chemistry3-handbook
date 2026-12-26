"""P5, Chapter 3, fig:rgd-ammonia-levels. The turning levels of ammonia up to J = 3 in columns of K, with their lines."""

from _p5_03 import FULL, JUMP, SHAKE, TURN, figure, page, say, says

H = 3.1
B, C = 9.9466, 6.2275
KINDS = ((TURN, "solid"), (SHAKE, "dashed"), (JUMP, "dotted"))


def height(j, k):
    return B * j * (j + 1) + (C - B) * k * k


@figure("p5-03-top-with-two-numbers", size=(FULL, H), kind="energy-profile",
        alt="The levels of ammonia in four columns for K = 0, 1, 2 and 3. Column 0 has J = 0 to 3 at 0, 20, 60 and 119 waves in a centimetre. The other columns begin at J = K and lie a little lower. Arrows go up from each level to the next one in the same column, and those from the same J have the same length.")
def draw(c):
    page(c, FULL, H)
    y0, s = 1.35, 4.9 / 120
    c.arrow((1.0, y0), (1.0, y0 + 125 * s), width=0.9)
    for t in (0, 40, 80, 120):
        c.tick((1.0, y0 + t * s), (1, 0))
        say(c, 0.88, y0 + t * s, str(t), pos="left", size="footnotesize")
    say(c, 0.1, 7.0, "height, cm⁻¹", color="mutedtext")
    for k in range(4):
        x = 2.0 + 2.8 * k
        say(c, x + 0.75, 0.75, f"$K = {k}$", pos="center", size="normalsize")
        for j in range(k, 4):
            y = y0 + height(j, k) * s
            c.segment((x, y), (x + 1.5, y), width=1.6)
            say(c, x + 1.6, y, f"$J = {j}$")
            if j < 3:
                colour, dash = KINDS[j]
                c.arrow((x + 0.35 + 0.35 * j, y), (x + 0.35 + 0.35 * j, y0 + height(j + 1, k) * s), color=colour, width=1.4, dash=dash)
    for j, (colour, dash) in enumerate(KINDS):
        say(c, 3.6 + 3.3 * j, 0.25, f"from $J = {j}$: {2 * B * (j + 1):.1f} cm⁻¹", color=colour)
    says(c, 13.3, 7.0, "calculated for a stiff molecule")
