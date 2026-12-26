"""F7, Chapter 7, fig:apt-mean. How many of the fifteen drawings each of the 24 turns leaves as it is."""

from _f7_07 import DARK, HEAD, OCTA, RIGHT, TURN, left, move, page, square, tint

from chb.figlib import FULL, figure


@figure("f7-07-mean-number-of-drawings", size=(FULL, 2.4), kind="graph",
        alt="A bar for each of the 24 turns of the octahedron. The move E has the height 15. The eight C3 have 0, the six C2 prime have 3, the six C4 have 1, and the three C2 have 3. A green broken line at the height 2 is the mean.")
def mean(c):
    page(c, FULL, 2.4)
    x0, y0, w, u = 1.0, 1.15, 0.43, 0.29
    x, total = x0, 0
    for many, name in HEAD["O"]:
        start = x
        for words in left("RRBBBB", OCTA[name]):
            n = len(words)
            total += n
            if n:
                square(c, (x + 0.05, y0), (x + w - 0.05, y0 + n * u), color=TURN, fill=tint(TURN, 0.6), width=0.9)
            else:
                c.segment((x + 0.08, y0), (x + w - 0.08, y0), color=TURN, width=2.4)
            x += w
        c.segment((start + 0.05, y0 - 0.15), (x - 0.05, y0 - 0.15), color="muted", width=0.8)
        c.label(((start + x) / 2, y0 - 0.52), move(name, many), pos="center", size="small", color=TURN)
        x += 0.12
    assert total == 48
    c.segment((x0 - 0.1, y0), (x0 - 0.1, y0 + 15.8 * u), color=DARK, width=1.0)
    for n in (0, 5, 10, 15):
        c.segment((x0 - 0.2, y0 + n * u), (x0 - 0.1, y0 + n * u), color=DARK, width=1.0)
        c.text((x0 - 0.3, y0 + n * u), str(n), pos="left", gap=0, size="small")
    c.segment((x0 - 0.1, y0 + 2 * u), (x + 0.1, y0 + 2 * u), color=RIGHT, width=1.8, dash="dashed")
    c.text((x + 0.15, y0 + 2 * u), "mean 2", pos="right", gap=0, size="small", color=RIGHT)
    c.label((6.9, 4.5), r"\frac{15 + 0 + 18 + 6 + 9}{24} = \frac{48}{24} = 2", pos="center")
    c.text((6.9, 3.5), "pairs that stay, for each of the 24 turns", size="small", color="mutedtext")
