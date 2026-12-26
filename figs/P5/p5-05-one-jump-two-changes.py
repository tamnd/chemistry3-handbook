"""P5, Chapter 5, fig:hcl-two-changes. Three views of the line R(2): the band, the molecule, and the two small ladders."""

from _p5_05 import FULL, MARKED, SHAKE, STATE0, STATE1, TURN, Frame, base, figure, hcl, ladder, line, math, molecule, page, say, says, teeth

H = 3.0


def turning(c, x, y, r, span):
    """Two bows around a molecule. The longer they are, the faster it turns."""
    for start in (60, 240):
        arc = [(x + r * math.cos(math.radians(start + span * k / 20)), y + r * math.sin(math.radians(start + span * k / 20))) for k in range(21)]
        c.path(arc, color=TURN, width=1.3)
        c.arrow(arc[-2], arc[-1], color=TURN, width=1.3)


@figure("p5-05-one-jump-two-changes", size=(FULL, H), kind="three-views",
        alt="Left, the band with two hills of thin lines, and the third line to the right of the hole is marked R(2). Middle, a molecule of hydrogen chloride below, which turns, and above, the same molecule, which turns faster and shakes. Right, two ladders of levels. A single arrow goes from J = 2 of the lower one to J = 3 of the upper one.")
def draw(c):
    page(c, FULL, H)
    for x, words in ((2.35, "the band"), (6.75, "the molecule"), (11.0, "its levels")):
        say(c, x, 7.25, words, pos="center", color="mutedtext", size="normalsize")
    f = Frame(c, (2640, 3080), (0, 1), (0.3, 1.5, 4.3, 5.4))
    lines = hcl()
    teeth(c, lines, f, "muted", 1.1)
    teeth(c, [line(lines, "R", 2)], f, MARKED, 2.4)
    say(c, *(f(line(lines, "R", 2)[2], 1) + (0, 0.25)), "R(2)", pos="center", color=MARKED)
    base(c, f, "place, cm⁻¹", (2700, 2900), over=0.25)
    molecule(c, 6.75, 2.0, "H", "Cl", 0.9, 25)
    turning(c, 6.75, 2.0, 0.95, 50)
    say(c, 6.75, 0.65, "before", pos="center")
    molecule(c, 6.75, 5.2, "H", "Cl", 1.05, 25)
    turning(c, 6.75, 5.2, 1.12, 85)
    u = (math.cos(math.radians(25)), math.sin(math.radians(25)))
    for s, a in ((-1, 0.78), (1, 0.88)):
        c.arrow((6.75 + s * a * u[0], 5.2 + s * a * u[1]), (6.75 + s * (a + 0.6) * u[0], 5.2 + s * (a + 0.6) * u[1]), color=SHAKE, width=1.3, dash="dashed", both=True)
    say(c, 6.75, 3.72, "after", pos="center")
    c.arrow((8.35, 2.2), (8.35, 4.9), color="muted", width=1.0)
    low = ladder(c, 9.6, 11.9, 0.7, 0.14, range(4))
    up = ladder(c, 9.6, 11.9, 4.3, 0.136, range(4), STATE1)
    c.arrow((10.7, low(2)), (10.7, up(3)), color=MARKED, width=1.8)
    say(c, 9.5, 1.3, "$v = 0$", pos="left", color=STATE0)
    say(c, 9.5, 5.4, "$v = 1$", pos="left", color=STATE1)
    says(c, 13.3, 0.25, "calculated, not to scale")
