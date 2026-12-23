"""P3, Chapter 11, fig:osm-problem-two-arms. The height of the potential of water in both arms of three tubes."""

from _p3_11 import BRINE, page, physics, sieve, top, words

from chb.figlib import WIDE, figure


@figure("p3-11-problem-two-arms", size=(WIDE, 2.8), aspect="auto", kind="energy-profile",
        alt="Levels of the potential of water, counted from pure water, in joules per mole. Tube 1: left 0, right minus 45. Tube 2: left minus 40, right minus 13. Tube 3: both minus 25.")
def arms(c):
    page(c, WIDE, 2.8)
    f = physics.Frame(c, (0, 9), (-50, 5), box=(1.3, 0.95, 10.5, 6.1))
    f.axes("", "", "", "", xticks=[], yticks=[-50, -40, -30, -20, -10, 0], over=0.12)
    top(c, 6.7, r"$\mu$ of the water, in J/mol", 0.3)
    for y in range(-50, 1, 10):
        c.segment(tuple(f(0, y)), tuple(f(9, y)), color="light", width=0.6)
    for k, (a, b) in enumerate(((0, -45), (-40, -13), (-25, -25))):
        m = 1.5 + 3 * k
        sieve(c, f(m, 0)[0], f(m, -50)[1], f(m, 3)[1], 12, width=1.6)
        c.segment(tuple(f(m - 1.15, a)), tuple(f(m - 0.15, a)), color=BRINE, width=3.0)
        c.segment(tuple(f(m + 0.15, b)), tuple(f(m + 1.15, b)), color=BRINE, width=3.0)
        words(c, f(m, 0)[0], 0.5, f"tube {k + 1}")
        if k == 0:
            words(c, *f(m - 0.65, -47), "left", "mutedtext", size="footnotesize")
            words(c, *f(m + 0.65, -47.9), "right", "mutedtext", size="footnotesize")
