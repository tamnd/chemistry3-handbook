"""P5, Chapter 1, fig:wlt-wrong-line-is-a-level. Lines that were taken for levels, and the levels to which they belong."""

from _p5_01 import FULL, GREY, SHAKE, WRONG, Frame, base, cross, figure, hook, page, say, says

H = 3.1
LINES = (30, 50, 80)


@figure("p5-01-wrong-line-is-a-level", size=(FULL, H), kind="drawing",
        alt="Below, on both sides, the same spectrum with lines at 30, 50 and 80. Left, crossed out, three levels at 30, 50 and 80. Right, with a hook, levels at 0, 30 and 80, and three arrows between them of the lengths 30, 50 and 80.")
def draw(c):
    page(c, FULL, H)
    for k in range(2):
        x = 0.5 + 7.1 * k
        s = Frame(c, (0, 90), (0, 1), (x, 0.95, x + 5.4, 1.65))
        for v in LINES:
            c.segment(s(v, 0), s(v, 1), color=SHAKE, width=2.0)
        base(c, s, "", LINES, over=0.2)
        f = Frame(c, (0, 1), (0, 90), (x, 2.75, x + 5.4, 6.6))
        for v in (LINES if k == 0 else (0, 30, 80)):
            c.segment(f(0.05, v), f(0.8, v), color=GREY if k == 0 else "ink", width=1.4)
            say(c, *f(0.83, v), f"{v}", color=GREY if k == 0 else "ink")
        if k == 0:
            c.segment(f(0.02, 18), f(0.86, 88), color=WRONG, width=1.6)
            c.segment(f(0.02, 88), f(0.86, 18), color=WRONG, width=1.6)
        else:
            for at, (a, b) in zip((0.2, 0.42, 0.64), ((0, 30), (30, 80), (0, 80)), strict=True):
                c.arrow(f(at, a), f(at, b), color=SHAKE, width=1.4, dash="dashed")
                say(c, *(f(at, (a + b) / 2 if b != 80 or a else 15) + (0.08, 0)), f"{b - a}", color=SHAKE, size="footnotesize")
        (cross if k == 0 else hook)(c, x + 0.15, 7.3)
        say(c, x + 0.5, 7.3, ("each line is a level", "each line is an arrow")[k], size="normalsize")
    c.segment((6.75, 0.6), (6.75, 7.5), color="muted", width=0.6)
    says(c, 13.4, 0.15, "invented")
