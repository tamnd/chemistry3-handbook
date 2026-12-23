"""O2, Chapter 6, fig:alp-deuterium. Pentan-3-one in heavy water with a base, at the start and at the end."""

from _o2 import page, tint
from _o2_01 import GREY, ink, say
from _o2_06 import DEUTER

from chb.figlib import FULL, figure

H = 2.1


@figure("o2-06-deuterium-in", size=(FULL, H), aspect="auto", kind="structure",
        alt="Pentan-3-one with all its atoms, two times. Left, all ten hydrogen atoms are grey with the letter H. Right, the four atoms on the two carbon atoms beside C=O are purple with the letter D, and the six atoms at the ends are still grey H.")
def heavy(c):
    page(c, FULL, H)
    y, s = 3.0, 0.93
    for x0, late in ((1.15, False), (8.5, True)):
        at = [(x0 + s * k, y) for k in range(5)]
        for p, q in zip(at, at[1:], strict=False):
            c.segment((p[0] + 0.2, y), (q[0] - 0.2, y), color="ink", width=1.0)
        for k, p in enumerate(at):
            c.label(p, r"\mathrm{C}", pos="center")
            if k == 2:
                for d in (-0.05, 0.05):
                    c.segment((p[0] + d, y + 0.22), (p[0] + d, y + 0.72), color="ink", width=1.0)
                c.label((p[0], y + 0.95), r"\mathrm{O}", pos="center", color=ink("O"))
                continue
            ways = [(0, 1), (0, -1)] + ([(-1, 0)] if k == 0 else [(1, 0)] if k == 4 else [])
            for u, v in ways:
                new = late and k in (1, 3)
                q = (p[0] + 0.78 * u, y + 0.95 * v)
                c.segment((p[0] + 0.2 * u, y + 0.22 * v), (q[0] - 0.2 * u, q[1] - 0.24 * v), color="ink", width=1.0)
                colour = DEUTER if new else GREY
                c.circle(q, 0.24, color=colour, width=0.9, fill=tint(colour, 0.75))
                c.label(q, r"\mathrm{D}" if new else r"\mathrm{H}", pos="center", color=colour if new else "ink")
        say(c, at[2][0], 1.15, "start: ten H" if not late else "end: six H and four D")
        say(c, at[2][0], 0.6, "mass 86" if not late else "mass 90", "mutedtext")
    c.path([(6.1, y), (7.05, y)], color="ink", width=1.0, arrow="->")
    say(c, 6.55, y + 0.75, r"\(\mathrm{D_2O}\)", DEUTER)
    say(c, 6.55, y + 0.35, "a base", "mutedtext")
