"""O2, Chapter 9, fig:bnz-path. Four gates for a ring, and the molecule that has to stop at each of them."""

from _o2_09 import BRICK, WRONG, chain_ring, cross, hook, lines, page, panel, sticks

from chb.figlib import FULL, figure

H = 2.65


@figure("o2-09-four-questions-path", size=(FULL, H), aspect="auto", kind="story",
        alt="A way from left to right through four gates. The gates ask: Is the ring closed? Is it flat? Is there a p orbital on each atom? Are there 2, 6 or 10 electrons? Benzene goes through "
            "all of them. Under the gates stand the molecules that had to stop: an open chain with three double bonds, the ring of eight, cycloheptatriene and cyclobutadiene.")
def path(c):
    page(c, FULL, H)
    y = 4.35
    panel(c, 0.1, y - 0.75, 13.36, y + 0.75, BRICK, 0.93)
    sticks(c, 0.95, y, 6, (0, 2, 4), bondlength=0.6, fill=BRICK)
    c.path([(1.7, y), (12.0, y)], color=BRICK, width=1.6, arrow="->")
    hook(c, 12.7, y, 0.3)
    ask = (("closed ring?",), ("flat?",), ("a p orbital", "on each atom?"), ("2, 6, 10, 14", "electrons?"))
    say = (("open chain",), ("bent",), (r"one $\mathrm{CH_2}$",), ("4 electrons",))
    for k, x in enumerate((2.95, 5.65, 8.35, 11.05)):
        for s in (-0.42, 0.42):
            c.path([(x + s, y - 0.95), (x + s, y + 0.95)], color="ink", width=2.2)
        c.path([(x - 0.62, y + 0.95), (x + 0.62, y + 0.95)], color="ink", width=2.8)
        lines(c, x, y + 1.6, ask[k])
        c.path([(x, y - 0.15), (x, 2.75)], color=WRONG, width=1.2, arrow="->")
        lines(c, x, 0.4, say[k], WRONG)
        cross(c, x + 0.27, 3.15, 0.13)
    m = 1.75
    chain_ring(c, 2.95, m, 0.7)
    sticks(c, 5.65, m, 8, (0, 2, 4, 6), bondlength=0.6, start=112.5)
    p = sticks(c, 8.35, m, 7, (1, 3, 5), bondlength=0.66)
    c.circle(p[0], 0.12, n=30, fill=WRONG, color=None)
    sticks(c, 11.05, m, 4, (0, 2), bondlength=0.85, start=135)
