"""S14, Chapter 1, fig:tie-near-and-far. The push and the pull on one nucleus of H2 at three distances, from the curve."""

from _s14_01 import MARK, PULL, PUSH, page, push_and_pull, tint, two_atoms

from chb.figlib import FULL, figure

CASES = ((200, "far: the pull wins"), (74, "right: they are equal"), (50, "too near: the push wins"))


@figure("s14-01-near-and-far", size=(FULL, 2.6), kind="graph",
        alt="Two hydrogen atoms at three distances with two bars for the push of the other nucleus and the pull of the electrons on one "
            "nucleus. At 200 pm the push is 5.8 and the pull 8.2 billionths of a newton. At 74 pm both are 42. At 50 pm the push is 92 "
            "and the pull 58.")
def near_and_far(c):
    page(c, FULL, 2.6)
    for k, (d, words) in enumerate(CASES):
        x = 2.3 + 4.45 * k
        push, pull = push_and_pull(d)
        two_atoms(c, x, 5.35, d, symbols=None, scale=0.0105)
        c.label((x, 4.45), rf"d = {d}\ \mathrm{{pm}}", pos="center")
        for j, (v, colour, name) in enumerate(((pull, PULL, "pull"), (push, PUSH, "push"))):
            u, h = x - 0.95 + 1.0 * j, 2.6 * v / 92.3
            c.path([(u, 0.95), (u + 0.8, 0.95), (u + 0.8, 0.95 + h), (u, 0.95 + h)], closed=True, color=colour, width=1.0,
                   fill=tint(colour, 0.7))
            if j:
                for i in range(1, int(h / 0.3) + 1):
                    c.segment((u, 0.95 + 0.3 * i), (u + 0.8, 0.95 + 0.3 * i), color=colour, width=0.6)
            c.label((u + 0.4, 0.95 + h), f"{v:.0f}" if v > 10 else f"{v:.1f}", pos="above", gap=2, color=colour)
            c.text((u + 0.4, 0.95), name, pos="below", gap=3)
        c.segment((x - 1.2, 0.95), (x + 1.1, 0.95), color="ink", width=0.8)
        c.text((x, 0.18), words, pos="center", color=MARK)
