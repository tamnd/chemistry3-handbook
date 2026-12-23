"""F3, Chapter 6, fig:prp-two-oxygens. The two oxygens of a molecule: two draws from the interval, or one."""

from random import Random

from _f3_06 import LATER, MEAN, READ

from chb.figlib import FULL, figure, tint

G = Random(3)
LEVELS = [(G.random(), G.random()) for _ in range(6)]


@figure("f3-06-two-oxygens", size=(FULL * 0.95, 2.0), panels=2, cols=2, kind="graph",
        alt="Two panels with six pairs of dots between two lines, the ends of the interval of oxygen. On the left the two dots of a pair stand at different "
            "heights. On the right both dots of a pair stand at the same height.")
def two_oxygens(cs):
    for c, one in zip(cs, (False, True), strict=True):
        c.polygon([(0, 0), (6.6, 0), (6.6, 2.4), (0, 2.4)], color=None, fill=tint(LATER, 0.88))
        for y, t in ((0, "15.99903"), (2.4, "15.99977")):
            c.segment((0, y), (6.6, y), color=LATER, width=0.9)
            c.text((-0.15, y), t, pos="left", gap=0, color=LATER, size="footnotesize")
        for k, (u, v) in enumerate(LEVELS):
            p, q = (0.4 + 1.1 * k, 2.4 * u), (0.8 + 1.1 * k, 2.4 * (u if one else v))
            c.segment(p, q, color="muted", width=0.9)
            c.point(p, r=2.8, color=READ)
            c.point(q, r=2.8, color=MEAN)
        c.text((3.3, -0.45), "six molecules" if not one else "six bottles", color="muted")
        c.caption = "one lot for both places" if one else "each place draws by itself"
