"""P5, Chapter 3, fig:rgd-levels-and-lines. Three views of the turning: the molecule, its levels, and its lines."""

from _p5 import molecule
from _p5_03 import CO_B, FULL, JUMP, SHAKE, TURN, Frame, base, figure, math, page, say, says

H = 3.0
KINDS = (("a", TURN, "solid"), ("b", SHAKE, "dashed"), ("c", JUMP, "dotted"), ("d", "#1D4ED8", "dash dot"))


@figure("p5-03-levels-apart-lines-even", size=(FULL, H), kind="three-views",
        alt="Left, a carbon monoxide molecule in the turning states J = 0 to 3, with a longer round arrow for each higher state. Middle, five levels at 0, 2, 6, 12 and 20 times one constant, so that the distances grow. "
            "Four arrows a, b, c, d lead from each level to the next one. Right, four lines a, b, c, d at equal distances.")
def draw(c):
    page(c, FULL, H)
    for x, words in ((1.75, "the molecule"), (6.0, "its levels"), (10.9, "its lines")):
        say(c, x, 7.25, words, pos="center", color="mutedtext", size="normalsize")
    for j in range(4):
        y = 1.0 + 1.62 * j
        molecule(c, 1.45, y, bond=0.8, angle=20)
        if j:
            r, span = 0.78, 28 + 38 * j
            for start in (40, 220):
                arc = [(1.45 + r * math.cos(math.radians(start + span * k / 20)), y + r * math.sin(math.radians(start + span * k / 20))) for k in range(21)]
                c.path(arc, color=TURN, width=1.2)
                c.arrow(arc[-2], arc[-1], color=TURN, width=1.2)
        say(c, 2.55, y, f"$J = {j}$")
    y0, k = 0.85, 0.285
    for j in range(5):
        y = y0 + k * j * (j + 1)
        c.segment((4.5, y), (7.2, y), width=1.5)
        say(c, 7.32, y, rf"$J = {j}$")
        say(c, 4.38, y, f"{CO_B * j * (j + 1):.1f}" if j else "0", pos="left", size="footnotesize")
    for j, (name, colour, dash) in enumerate(KINDS):
        x = 4.85 + 0.62 * j
        a, b = y0 + k * j * (j + 1), y0 + k * (j + 1) * (j + 2)
        c.arrow((x, a), (x, b), color=colour, width=1.5, dash=dash)
        say(c, x + 0.1, (a + b) / 2, name, color=colour)
    say(c, 4.5, 0.35, "height in cm⁻¹", color="mutedtext", size="footnotesize")
    f = Frame(c, (0, 17), (0, 1), (8.95, 1.35, 12.75, 4.6))
    base(c, f, "place, cm⁻¹", (0, 5, 10, 15))
    for j, (name, colour, dash) in enumerate(KINDS):
        x = 2 * CO_B * (j + 1)
        c.segment(f(x, 0), f(x, 1), color=colour, width=2.0, dash=dash)
        say(c, *(f(x, 1) + (0, 0.25)), name, pos="center", color=colour)
    for j in range(3):
        c.arrow(f(2 * CO_B * (j + 1), 0.3) + (0.06, 0), f(2 * CO_B * (j + 2), 0.3) - (0.06, 0), color="muted", width=0.8, both=True)
    says(c, 13.2, 5.7, "calculated from B")
