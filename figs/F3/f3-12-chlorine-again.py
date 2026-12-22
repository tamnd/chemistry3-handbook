"""F3, Chapter 12, fig:awt-chlorine-again. The two kinds of chlorine atoms, the mean without votes and the mean with votes."""

from _f3_12 import CHLORINE, HEAVY, LIGHT, MEAN, mean_mass, tint

from chb.figlib import FULL, figure

U = 3.7                                   # cm for 1 u
(LOW, A, _), (HIGH, B, _) = CHLORINE


@figure("f3-12-chlorine-again", size=(FULL, 2.4), kind="graph",
        alt="An axis of mass from 34.6 to 37.4 u. A tall bar with 76 atoms stands at 34.97 and a short one with 24 atoms at 36.97. "
            "A broken line marks the middle between them, 35.97. A full line marks the mean of all 100 atoms, 35.45, "
            "which is much nearer to the tall bar.")
def chlorine_again(c):
    def x(m):
        return U * (m - 34.4)
    c.arrow((x(34.5), 0), (x(37.75), 0), width=0.8)
    c.text((x(37.75), -0.42), "mass in u", pos="left", gap=0)
    for t in (35, 36, 37):
        c.label((x(t), 0), str(t), pos="below", tick=True)
    for m, s, colour in ((LOW, A, LIGHT), (HIGH, B, HEAVY)):
        h = 4.6 * s
        c.polygon([(x(m) - 0.24, 0), (x(m) + 0.24, 0), (x(m) + 0.24, h), (x(m) - 0.24, h)], fill=tint(colour, 0.35), color=colour, width=0.9)
        c.text((x(m), h + 0.62), f"{m:.2f} u", pos="center", color=colour)
        c.text((x(m), h + 0.24), f"{100 * s:.0f} of 100 atoms", pos="center", color=colour, size="footnotesize")
    mid, mean = (LOW + HIGH) / 2, mean_mass(CHLORINE)
    c.path([(x(mid), 0), (x(mid), 2.0)], color="muted", width=1.0, dash="dashed")
    c.text((x(mid) + 0.12, 2.0), f"{mid:.2f}, halfway", pos="right", gap=0, color="muted")
    c.segment((x(mean), 0), (x(mean), 2.75), color=MEAN, width=1.8)
    c.text((x(mean) + 0.12, 2.75), f"{mean:.2f}, each atom has a vote", pos="right", gap=0, color=MEAN)
