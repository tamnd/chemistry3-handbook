"""S15, Chapter 8, fig:yld-lime-kiln-in-numbers. Limestone, the promise and the lime on the scale as three bars."""

from _s15 import STRUT, page
from _s15_08 import M, MADE, OTHER, STONE, lying

from chb.figlib import FULL, figure

LIME, GAS, GOT = 100 * M["CaO"] / M["CaCO3"], 100 * M["CO2"] / M["CaCO3"], 50.4
assert f"{LIME:.1f} {GAS:.1f} {GOT / LIME:.2f}" == "56.0 44.0 0.90"
K = 0.1                                           # cm on the page for 1 kg


@figure("s15-08-lime-kiln-in-numbers", size=(FULL, 1.75), kind="graph",
        alt="Three bars under each other, all in the same measure. In the kiln: 100 kg of limestone. The equation says: 56.0 kg of lime and 44.0 kg of CO2. On the scale: 50.4 kg of lime, and a dashed empty part of 5.6 kg.")
def f(c):
    page(c, FULL, 1.75)
    for y, words, parts in ((3.2, ("into the", "kiln"), [(100, STONE, "100 kg of limestone")]), (1.9, ("the equation", "promises"), [(LIME, MADE, "56.0 kg of lime"), (GAS, OTHER, r"44.0 kg of CO$_2$")]),
                            (0.6, ("on the", "scale"), [(GOT, MADE, "50.4 kg of lime"), (LIME - GOT, None, "")])):
        for k, t in enumerate(words):
            c.text((1.35, y + 0.6 - 0.4 * k), STRUT + t)
        end = lying(c, 2.75, y, 0.8, parts, K)[-1]
    c.text((end + 0.15, 1.0), STRUT + "5.6 kg are missing", pos="right", color="mutedtext")
