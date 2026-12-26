"""O3, Chapter 13: problem fork on paper."""

from _o3_13 import FOUR, GREY, INK, fork_paper, page, words
from chb.figlib import FULL, figure


@figure("o3-13-problem-fork-on-paper", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The map with the fork. Four arrows start at the pass. A: from the middle, straight on. B: from a place a little to "
            "the left, straight on. C: from a place a little to the right, pointing to the left. D: from the middle, pointing to "
            "the right.")
def problem_fork_on_paper(c):
    page(c, FULL, 2.75)
    m = fork_paper(c)
    lens, k = (11.65, 3.6), 2.9                                     # the middle of the pass, larger: cm for 1 Å
    c.rounded_rect(10.35, 2.05, 13.3, 5.15, 0.1, color=GREY, width=0.8, fill="#F8FAFC", layer=1)
    words(c, lens[0], 5.5, "the pass, larger")
    c.segment((lens[0] - 0.9, 2.2), (lens[0] - 0.9, 5.0), color=GREY, width=0.7, dash="dashed")
    c.segment((10.45, lens[1]), (11.7, lens[1]), color="#7A5A1E", width=0.8, dash="dashed")
    for name, (vx, vy, y) in FOUR.items():
        c.arrow(m(0, y), m(0.06 * vx, y + 0.06 * vy), color=INK, width=1.0)
        p = (lens[0] - 0.9, lens[1] + k * y)
        q = (p[0] + 0.08 * k * vx, p[1] + 0.08 * k * vy)
        c.arrow(p, q, color=INK, width=1.6)
        c.circle(p, 0.09, fill=INK, color="white", width=0.6, layer=3)
        words(c, q[0] + 0.25, q[1] + {"A": -0.05, "B": 0.1, "C": 0.12, "D": -0.12}[name], name)
