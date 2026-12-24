"""P7, Chapter 14, fig:abs-why-they-differ. Which source has the skin of the water inside."""

from _p7 import page
from _p7_14 import EV, LEFT, words

from chb.figlib import FULL, figure

assert [f"{v / EV:.2f}" for v in LEFT.values()] == ["4.28", "4.44"]


@figure("p7-14-why-they-differ", size=(FULL, 1.4), kind="map",
        alt="A table with three rows. A liquid surface, measured with mercury: the skin is inside, 4.44 with 0.02 volts. A computer that builds the surface: inside, 4.42 with 0.09. Groups of ions and water: not inside, 4.28 with 0.08.")
def differ(c):
    page(c, FULL, 1.4)
    words(c, (0.3, 6.6, 10.1), ("Source", "Skin inside?", "Value, V"),
          (("a surface of the liquid, measured", "yes", "4.44 ± 0.02"), ("a computer that builds the surface", "yes", "4.42 ± 0.09"),
           ("groups of ions and water, measured", "no", "4.28 ± 0.08")), 3.1, 0.86, 13.2)
