"""P5, Chapter 4, fig:shk-one-line. The equal rungs of a perfect spring, the arrows over one step, and their one line."""

from _p5 import cross
from _p5_04 import FULL, GREY, SHAKE, Frame, across, figure, page, say, says

H = 2.6


@figure("p5-04-one-line-from-a-ladder", size=(FULL, H), kind="drawing",
        alt="Left, a parabola with five equal rungs, numbered 0 to 4. Four dashed arrows over one step have the same length. A fifth arrow over two steps is crossed out. Right, a spectrum with one single line at one step.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (-3.4, 3.4), (0, 5.4), (0.5, 0.7, 7.7, 5.9))
    f.curve(lambda q: q * q / 2, -3.28, 3.28, color="ink", width=1.4)
    for v in range(5):
        e = v + 0.5
        q = (2 * e) ** 0.5
        c.segment(f(-q, e), f(q, e), width=1.2)
        say(c, *(f(q, e) + (0.15, 0)), f"$v = {v}$" if v == 0 else str(v))
    for v, q in enumerate((0.0, -0.5, 0.35, -0.9)):
        c.arrow(f(q, v + 0.5), f(q, v + 1.5), color=SHAKE, width=1.4, dash="dashed")
    c.arrow(f(1.25, 1.5), f(1.25, 3.5), color=GREY, width=1.2, dash="dotted")
    cross(c, *f(1.25, 2.78), 0.15)
    g = Frame(c, (0, 2.5), (0, 1), (9.2, 1.5, 13.0, 4.4))
    across(c, g, (), "")
    for n, w in ((1, "one step"), (2, "two")):
        c.tick(g(n, 0), (0, 1))
        say(c, *(g(n, 0) - (0, 0.3)), w, pos="center")
    c.segment(g(1, 0), g(1, 0.9), color=SHAKE, width=2.2)
    say(c, *(g(1, 0.9) + (0, 0.3)), "all in one place", pos="center", color=SHAKE)
    say(c, 13.0, 0.75, "wavenumber", pos="left", color="mutedtext")
    says(c, 13.3, 0.2, "drawn")
