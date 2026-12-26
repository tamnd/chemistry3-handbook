"""Q1, Chapter 14, fig:mis-two-natural-shares. The shares of the two configurations of H2 against the distance."""

from _q1_14 import BETTER, INK, ONE, WALL, frame, page, read, text

from chb.figlib import figure

W, H = 5.0, 2.7


@figure("q1-14-two-natural-shares", size=(W, H), kind="graph",
        alt="Two curves against the distance from 1 to 10 bohr. The share of the first configuration starts near 100 percent and falls to 50, the share of the second one starts near 0 and rises to 50. At 6 bohr they have nearly met.")
def shares(c):
    page(c, W, H)
    r = read("h2-curve")
    x = [q["R_bohr"] for q in r]
    f = frame(c, (1, 10), (0, 1.05), (1.4, 1.1, 9.2, 5.85))
    f.axes("", "", xticks=(2, 4, 6, 8, 10), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=[r"0", r"25\,\%", r"50\,\%", r"75\,\%", r"100\,\%"], over=(0.1, 0.2))
    c.segment(f(1, 0.5), f(10, 0.5), color=WALL, width=0.8, dash="dotted")
    a, b = ([q[k] for q in r] for k in ("share1_two", "share2_two"))
    assert abs(a[-1] - 0.5) < 0.01 and b[x.index(1.4)] < 0.02 and b[x.index(2)] < 0.04
    f.curve((x, a), color=BETTER, width=2.1)
    f.curve((x, b), color=ONE, width=2.1, dash="dashed")
    text(c, *f(3.6, 0.88), r"both in $\psi_1$", BETTER, "right", gap=0)
    text(c, *f(3.6, 0.12), r"both in $\psi_2$", ONE, "right", gap=0)
    text(c, *f(1.0, 1.13), "share", INK, "left", gap=6)
    text(c, *f(5.5, 0), "distance in bohr", INK, "below", gap=20)
