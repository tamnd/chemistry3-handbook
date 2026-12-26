"""P5, Chapter 1, fig:wlt-line-is-a-difference. Three molecules on paper. The still picture of the moving figure."""

from _p5_01 import BACK, FULL, GREY, SHAKE, Frame, base, figure, levels, page, say, says, tint

H = 3.0
CASES = ((1000, 3000), (500, 3000), (1000, 3500))


@figure("p5-01-line-is-a-difference", size=(FULL, H), kind="graph",
        alt="Three pairs of levels and below each one its spectrum with one line. First, levels at 1000 and 3000 and a line at 2000. Second, levels at 500 and 3000 and a line at 2500. Third, levels at 1000 and 3500 and a line at 2500 again.")
def draw(c):
    page(c, FULL, H)
    for k, (low, high) in enumerate(CASES):
        x = 0.35 + 4.5 * k
        f = Frame(c, (0, 1), (0, 4000), (x, 2.35, x + 3.7, 7.0))
        c.polygon([(x, 0.85), (x + 3.7, 0.85), (x + 3.7, 1.75), (x, 1.75)], color=GREY, width=0.7, fill=tint(GREY, 0.8), layer=BACK)
        s = Frame(c, (0, 4000), (0, 1), (x, 0.85, x + 3.7, 1.75))
        levels(c, x + 0.2, x + 2.4, f(0, low)[1], f(0, high)[1], (f"{low}", f"{high}"), SHAKE, at=0.5, dash="dashed")
        say(c, x + 1.42, f(0, (low + high) / 2)[1], f"{high - low}", color=SHAKE, gap=2)
        c.segment(s(high - low, 0), s(high - low, 1), color=SHAKE, width=2.6)
        base(c, s, "", (0, 1000, 2000, 3000, 4000), over=0.0)
        say(c, x, 7.35, ("a molecule", "lower level moved", "both moved from the second")[k], color="mutedtext")
    say(c, 0.35, 0.1, "place of the line", color="mutedtext")
    says(c, 13.4, 0.1, "invented")
