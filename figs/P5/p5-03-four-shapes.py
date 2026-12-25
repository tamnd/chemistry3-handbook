"""P5, Chapter 3, fig:rgd-four-shapes. Four small molecules with their three axes of turning. The still picture of the moving figure."""

from _p5_03 import FULL, figure, page, say
from _p5_03_shapes import moments, show

H = 2.6
ROWS = (("CO2", "carbon dioxide", "a stick", "two equal, one zero", 1.75), ("NH3", "ammonia", "a top", "two equal", 5.1), ("CH4", "methane", "a ball", "three equal", 8.4), ("H2O", "water", "crooked", "three different", 11.75))


@figure("p5-03-four-shapes", size=(FULL, H), kind="molecule-3d",
        alt="Four molecules, each with three axes through its middle of mass. Carbon dioxide: two solid axes across the stick and a dashed one along it. Ammonia: two solid axes and a dashed one through the nitrogen. "
            "Methane: three solid axes. Water: one solid, one dashed and one dotted axis.")
def draw(c):
    page(c, FULL, H)
    for name, word, shape, equal, x in ROWS:
        m = sorted(moments(name))
        assert (name == "CO2" and m[0] < 1e-6) or (name == "NH3" and abs(m[0] - m[1]) < 1) or (name == "CH4" and m[2] - m[0] < 1e-6) or (name == "H2O" and m[1] - m[0] > 1000)
        show(c, name, x, 3.85, turn=25, tilt=20, up=205)
        say(c, x, 1.45, word, pos="center", size="normalsize")
        say(c, x, 0.95, shape, pos="center", color="mutedtext")
        say(c, x, 0.5, equal, pos="center", color="mutedtext")
