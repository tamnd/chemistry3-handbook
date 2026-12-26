"""P5, Chapter 1, fig:wlt-what-room-heat-reaches. A hundred molecules at 298 K on three ladders."""

from _p5_01 import CO, FULL, JUMP, JUMP_CO, MARK, SHAKE, TURN, crowd, factor, figure, page, say, says, tint

H = 3.6


def hundred():
    """The shares of the turning states as whole molecules: the largest remainders get the last ones."""
    share = [100 * s for s in crowd(CO.b(), 298.0, CO.d)]
    whole = [int(s) for s in share]
    for j in sorted(range(len(share)), key=lambda j: whole[j] - share[j])[:100 - sum(whole)]:
        whole[j] += 1
    return whole


@figure("p5-01-what-room-heat-reaches", size=(FULL, H), kind="graph",
        alt="Left, about twenty steps of turning, close together. The hundred dots are spread over them, with one on the lowest step and most, eight, near the eighth step. Middle, two steps of shaking, and all hundred dots stand on the lower one. Right, two states of the electrons, and all hundred dots stand on the lower one.")
def draw(c):
    page(c, FULL, H)
    n = [k for k in hundred() if k]
    assert sum(n) == 100 and max(n) == n[7] == 8 and 100 * factor(CO.step()) < 0.01 and 100 * factor(JUMP_CO) < 1e-100
    for j, many in enumerate(n):
        y = 0.65 + 0.345 * j
        c.segment((0.75, y), (4.7, y), color=TURN, width=0.8)
        if j % 5 == 0:
            say(c, 0.65, y, f"{j}", pos="left", size="footnotesize", color=TURN)
        for i in range(many):
            c.circle((1.1 + 0.36 * i, y + 0.12), 0.1, color=TURN, width=0.4, fill=TURN, layer=MARK)
    for x, colour, words, high in ((5.6, SHAKE, "2143", 7.2), (9.9, JUMP, "64,750", 7.2)):
        c.segment((x, high), (x + 3.4, high), color=colour, width=1.3)
        c.segment((x, 0.65), (x + 3.4, 0.65), color=colour, width=1.3)
        for i in range(100):
            c.circle((x + 0.35 + 0.3 * (i % 10), 0.8 + 0.27 * (i // 10)), 0.1, color=colour, width=0.4, fill=colour, layer=MARK)
        c.arrow((x + 1.7, 3.7), (x + 1.7, high), color="muted", width=0.9)
        say(c, x + 1.8, 5.4, words, color=colour, size="normalsize")
        say(c, x + 1.7, high + 0.35, "nobody here", pos="center", color="mutedtext", size="footnotesize")
    for x, colour, words in ((0.75, TURN, "turning"), (5.6, SHAKE, "shaking"), (9.9, JUMP, "electrons")):
        say(c, x, 8.6, words, color=colour, size="normalsize")
    say(c, 0.75, 0.15, r"$J$ at the left, distances of the others in $\text{cm}^{-1}$, each ladder with its own scale", color="mutedtext", size="footnotesize")
    says(c, 13.4, 8.6, "computed")
