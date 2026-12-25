"""B2, Chapter 4, fig:nad-map. The map of metabolism with a sign at each place where trays are filled."""

from _b2_04 import SMALL, Map, page, say, tray
from chb.figlib import FULL, figure

H = 3.5


@figure("b2-04-map-the-trays", size=(FULL, H), kind="map",
        alt="The map of the volume. A filled round tray stands beside the street from the trioses to pyruvate, beside the street from pyruvate to "
            "the acetyl group, at the citric acid cycle and beside the last part of the street of the fats, inside the mitochondrion, and in the leaf, there with the name NADPH. A filled "
            "square tray stands at the cycle and at the fats. The street from the cycle to the respiratory chain is blue and wide.")
def draw(c):
    page(c, FULL, H)
    m = Map(c, lit=("trays",), seen=(1, 2, 3))
    m.mark("glycolysis", "nadh", part=1, at=0.5, off=0.32)
    m.mark("to-acetyl", "nadh", at=0.68, off=0.42)
    tray(c, 5.95, 2.75, True, False, 0.17, "")
    tray(c, 5.95, 2.32, True, True, 0.17, "")
    m.mark("fats", "nadh", at=0.79, off=-0.34)
    m.mark("fats", "qh2", at=0.9, off=-0.34)
    tray(c, 1.65, 2.75, True, False, 0.17, "")
    say(c, 1.65, 2.38, "NADPH", size=SMALL)
