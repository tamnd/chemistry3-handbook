"""Q1, Chapter 14, fig:mis-problem-quantum-computer. Water molecules in cc-pVDZ: numbers to store on the left scale, quantum bits on the right one."""

from _q1_14 import BETTER, INK, MOST, ONE, frame, math, page, text, turned, ways

from chb.figlib import figure

H = 2.9
BITS = [48 * k for k in range(1, 7)]
assert BITS == [48, 96, 144, 192, 240, 288]


@figure("q1-14-problem-quantum-computer", size=(MOST, H), kind="graph",
        alt="A graph for one to six water molecules with two scales. Dots for the numbers of an ordinary computer climb from ten to the 9 to ten to the 62 on the left scale in powers of ten. Squares for the quantum bits climb in a straight line from 48 to 288 on the right scale.")
def quantum(c):
    page(c, MOST, H)
    box = (2.1, 1.35, 9.9, 6.4)
    f, g = frame(c, (0.5, 6.5), (0, 70), box), frame(c, (0.5, 6.5), (0, 350), box)
    f.axes("", "", xticks=range(1, 7), yticks=range(0, 71, 10), yticklabels=["1"] + [rf"$10^{{{k}}}$" for k in range(10, 71, 10)], grid=False, over=(0, 0.2))
    c.segment(g(6.5, 0), g(6.5, 350), color=INK, width=0.9)
    for v in range(0, 351, 50):
        c.segment(g(6.5, v), g(6.5, v) + (0.1, 0), color=INK, width=0.9)
        text(c, g(6.5, v)[0] + 0.1, g(6.5, v)[1], str(v), INK, "right", gap=3)
    one = [f(k, math.log10(ways(24 * k, 10 * k))) for k in range(1, 7)]
    two = [g(k, b) for k, b in zip(range(1, 7), BITS)]
    c.path(one, color=ONE, width=1.0, dash="dashed")
    c.path(two, color=BETTER, width=1.0)
    for p in one:
        c.circle(p, 0.11, n=40, color=ONE, fill=ONE)
    for x, y in two:
        c.path([(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)], closed=True, color=BETTER, fill="white", width=1.2)
    text(c, *one[2], "numbers", ONE, "above left", gap=6)
    text(c, *two[3], "quantum bits", BETTER, "below right", gap=6)
    text(c, *f(3.5, 0), "water molecules", INK, "below", gap=20)
    turned(c, 0.75, 3.9, "numbers to store", 90, "center")
    turned(c, 11.55, 3.9, "quantum bits", 270, "center")
