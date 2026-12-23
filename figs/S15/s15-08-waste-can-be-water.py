"""S15, Chapter 8, fig:yld-waste-can-be-water. What leaves for one kilogram of iron on the two ways."""

from _s15 import GREY, MARK, STRUT, WATER, page
from _s15_08 import M, OTHER, cloud, drop

from chb.figlib import FULL, figure, tint

CO2, H2O = (3 * M[s] / (2 * M["Fe"]) for s in ("CO2", "H2O"))
assert f"{CO2:.2f} {H2O:.2f}" == "1.18 0.48"


@figure("s15-08-waste-can-be-water", size=(FULL, 1.85), kind="drawing",
        alt="Left, with CO: from a block of 1 kg of iron an arrow goes up to a cloud, 1.18 kg of CO2. Right, with H2: from an equal block an arrow goes to a large drop, 0.48 kg of water.")
def f(c):
    page(c, FULL, 1.85)
    c.segment((6.73, 0.4), (6.73, 4.4), color="light", width=1.0)
    for x, words in ((1.9, "with CO"), (8.7, r"with H$_2$")):
        c.path([(x - 1.1, 0.8), (x + 1.1, 0.8), (x + 0.9, 1.75), (x - 0.9, 1.75)], closed=True, width=1.0, fill=tint(GREY, 0.6))
        c.text((x, 1.27), STRUT + "1 kg of iron")
        c.text((x, 0.42), STRUT + words, size="large")
    c.arrow((2.6, 1.95), (3.7, 2.75), color=MARK, width=1.5)
    cloud(c, 4.6, 3.3, 3.2, 1.6, ("1.18 kg", r"of CO$_2$"), OTHER)
    c.arrow((9.4, 1.95), (10.4, 2.6), color=MARK, width=1.5)
    drop(c, 11.5, 2.75, 0.9, WATER)
    c.text((11.5, 2.95), STRUT + "0.48 kg")
    c.text((11.5, 2.5), STRUT + "of water")
