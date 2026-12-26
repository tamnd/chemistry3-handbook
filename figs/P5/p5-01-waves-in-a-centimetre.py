"""P5, Chapter 1, fig:wlt-waves-in-a-centimetre. Ten waves and twenty waves on one centimetre."""

from _p5_01 import FULL, JUMP, SHAKE, figure, math, page, say

H = 1.95


@figure("p5-01-waves-in-a-centimetre", size=(FULL, H), kind="drawing",
        alt="A ruler of one centimetre, much enlarged, with ten marks. Above, a wave with ten periods on the ruler. Below, a wave with twenty periods on the same length.")
def draw(c):
    page(c, FULL, H)
    x0, x1 = 0.4, 10.4
    for n, y, colour, name in ((10, 4.1, SHAKE, "10 cm⁻¹"), (20, 1.75, JUMP, "20 cm⁻¹")):
        c.path([(x0 + (x1 - x0) * k / 800, y + 0.42 * math.sin(math.tau * n * k / 800)) for k in range(801)], color=colour, width=1.5, dash="solid")
        say(c, 10.75, y + 0.25, f"{n} waves", color=colour, size="normalsize")
        say(c, 10.75, y - 0.25, "$" + name.replace(" cm⁻¹", r"\ \text{cm}^{-1}") + "$", color=colour, size="normalsize")
    c.polygon([(x0, 2.62), (x1, 2.62), (x1, 3.25), (x0, 3.25)], color="ink", width=0.9)
    for k in range(1, 10):
        c.segment((x0 + k, 2.62), (x0 + k, 2.9 if k != 5 else 3.02), width=0.8)
    c.arrow((x0, 0.7), (x1, 0.7), both=True, width=0.8)
    say(c, (x0 + x1) / 2, 0.35, "one centimetre, enlarged ten times", pos="center", color="mutedtext")
