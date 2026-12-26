"""P5, Chapter 8, fig:fcp-shape. The width of a smooth band against the change of the bond, for two equal springs."""

from _p5_08 import FULL, JUMP, SHAKE, Frame, W, axes, figure, num, page, say, says, width_at_half

H = 2.95


@figure("p5-08-shape-tells-the-shift", size=(FULL, H), kind="graph",
        alt="The width of a smooth band at half of its height against the change of the bond from 0 to 40 picometres. Two straight lines begin at zero. The one for a step of 1,500 per centimetre is steep and reaches 6,000 at 14 picometres. The one for a step of 200 per centimetre reaches 2,700 at 40 picometres.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 40), (0, 6000), (1.7, 1.2, 12.8, 6.6))
    axes(c, f, (0, 10, 20, 30, 40), (0, 1000, 2000, 3000, 4000, 5000, 6000), y="width at half height in cm⁻¹", yn=num)
    for step, sigma, colour, dash in ((1500, 4.0, SHAKE, "solid"), (200, 3.5, JUMP, "dashed")):
        end = min(40, 6000 / width_at_half(step, sigma, 1))
        c.segment(f(0, 0), f(end, width_at_half(step, sigma, end)), color=colour, width=1.8, dash=dash)
    say(c, *f(14.5, 5300), "a stiff spring: one step is 1,500 cm⁻¹", color=SHAKE)
    say(c, *f(21, 700), "a soft spring: one step is 200 cm⁻¹", color=JUMP)
    say(c, 1.7, 0.35, "change of the bond in pm", color="mutedtext")
    says(c, W - 0.6, 0.35, "computed for two equal springs")
