"""I2, Chapter 6, fig:spn-iron-swells. One molecule of iron(II) with two ligands phen and two NCS, with low and with high spin, on one scale."""

from _i2_06 import page, panel, say
from _i2_06_iron import PM, draw
from chb.figlib import FULL, figure


@figure("i2-06-iron-swells", size=(FULL, 3.0), aspect="auto", kind="molecule-3d",
        alt="The same molecule twice in the same view: iron in the middle, two flat double hooks of carbon and nitrogen and two chains N, C, S. Left, low spin, the six distances from iron to nitrogen are 194 to 199 picometres. Right, high spin, "
            "they are 208 to 222 picometres.")
def iron_swells(c):
    page(c, FULL, 3.0)
    for x0, share, words, more in ((0.1, 0.0, "low spin", "no single electron"), (6.8, 1.0, "high spin", "four single electrons")):
        panel(c, x0, 0.1, x0 + 6.55, 7.5)
        draw(c, (x0 + 3.28, 3.95), share, turn=62, tilt=14, scale=0.0058)
        say(c, x0 + 0.3, 7.05, words, pos="right", bold=True)
        say(c, x0 + 6.25, 7.05, more, pos="left", hue="muted")
        d = [v for v, _ in PM[share]]
        say(c, x0 + 3.28, 0.55, f"Fe to N: {d[0]:.0f} to {d[-1]:.0f} pm", bold=True)
