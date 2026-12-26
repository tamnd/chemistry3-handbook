"""P5, Chapter 13, fig:sky-each-doubling. The edge against the amount, on a scale of doublings and on a normal scale."""

from _p5_13 import BITE, COOL, FULL, Frame, base, edge, figure, math, page, say, says, side

H = 3.5


@figure("p5-13-each-doubling-one-step", size=(FULL, H), kind="graph",
        alt="Two graphs of one thing. Above, the amounts 35, 70, 140, 280, 560 and 1120 stand at equal distances, and the edge goes up along a straight line by 8 for each step. Below, on a normal scale from 0 to 1200, the same six points lie on a curve that gets flatter.")
def draw(c):
    page(c, FULL, H)
    amounts = [35 * 2 ** k for k in range(6)]
    for y0, name in ((5.0, "a scale of doublings"), (0.95, "a normal scale")):
        up = y0 > 3
        f = Frame(c, (0, 5.35) if up else (0, 1200), (45, 96), (1.3, y0, 12.8, y0 + 2.75))
        at = (lambda ppm: math.log2(ppm / 35)) if up else (lambda ppm: ppm)  # noqa: E731
        c.path([f(at(p), edge(p)) for p in range(35, 1191, 5)], color=COOL, width=1.6)
        for p in amounts:
            c.circle(f(at(p), edge(p)), 0.08, color=COOL, width=0.8, fill=COOL)
        if up:
            for p in amounts[:-1]:
                a, b = f(at(p), edge(p)), f(at(2 * p), edge(2 * p))
                c.segment(a, (b[0], a[1]), color=BITE, width=0.7, dash="dashed")
                c.segment((b[0], a[1]), b, color=BITE, width=0.9)
            say(c, *(f(3, 72.0) + (0.1, 0.0)), "8 for each doubling", color=BITE, size="footnotesize")
            c.arrow(f(0, 45), f(5.35, 45) + (0.3, 0), width=0.8)
            for p in amounts:
                c.tick(f(at(p), 45), (0, 1))
                say(c, *(f(at(p), 45) - (0, 0.24)), f"{p}", pos="center", size="footnotesize")
        else:
            base(c, f, "carbon dioxide, parts in a million", range(0, 1201, 200))
        side(c, f, "", (50, 60, 70, 80, 90), over=0.2)
        say(c, 12.8, y0 + 0.4, name, pos="left")
    say(c, 0.2, 8.45, "the edge, cm⁻¹ from the middle")
    says(c, 13.2, 8.45, "calculated")
