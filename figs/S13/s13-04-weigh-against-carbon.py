"""S13, Chapter 4, fig:iso-weigh-against-carbon. Three atoms of helium against one atom of carbon-12."""

from _s13 import page
from _s13_04 import ISO, LIGHT, RARE, balance

from chb.figlib import FULL, figure

HE = ISO["He"][0][1]
assert f"{3 * HE:.3f}" == "12.008"


@figure("s13-04-weigh-against-carbon", size=(FULL, 2.3), kind="drawing",
        alt="Two balances. On the first one an atom of carbon-12 stands against one atom of helium-4, and the carbon side is far down. On the "
            "second one carbon-12 stands against three atoms of helium-4, and the beam is level.")
def weigh(c):
    page(c, FULL, 2.3)
    for x, n, tilt, words in ((3.4, 1, 14, "one helium is too light"), (10.0, 3, 0, "three are right, as well as an eye can tell")):
        balance(c, x, 1.15, [(RARE, "12", 0.5)], [(LIGHT, "4", 0.29)] * n, tilt=tilt, arm=1.75, drop=1.5, height=3.2, pan=1.4)
        c.text((x, 0.55), words, pos="center")
    c.text((1.6, 5.3), "carbon-12", pos="center", size="footnotesize", color="mutedtext")
    c.text((5.2, 5.3), "helium-4", pos="center", size="footnotesize", color=LIGHT)
