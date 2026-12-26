"""T3, Chapter 3, fig:cta-three-roads. Three sums of formulas with ethyl acetate at the end."""

from _t3 import GONE, MASS, page, says, words
from _t3_03 import economy, split

from chb.figlib import figure

ROWS = (("acetic acid and ethanol to ethyl acetate", "acetic acid + ethanol", "water"), ("ethanol to ethyl acetate", "2 ethanol", "hydrogen"),
        ("ethene and acetic acid to ethyl acetate", "ethene + acetic acid", "nothing"))


@figure("t3-03-same-product-three-roads", size=(5.3, 2.6), kind="graph",
        alt="Three bars for one product, ethyl acetate. From acetic acid and ethanol 83.0 percent of the mass end in the product and water leaves. From two ethanol 95.6 percent, and hydrogen leaves. From ethene and acetic acid 100 percent, and nothing leaves.")
def roads(c):
    page(c, 5.3, 2.6)
    for i, (key, text, leaves) in enumerate(ROWS):
        y = 4.9 - 1.6 * i
        words(c, 0.3, y + 0.85, text, pos="right")
        words(c, 10.3, y + 0.85, "leaves: " + leaves, pos="left", colour=GONE)
        split(c, 0.3, y, 10.0, 0.55, economy(key) / 100)
        words(c, 10.6, y + 0.28, f"{economy(key):.1f}\\%" if economy(key) < 99.99 else "100\\%", pos="right", colour=MASS)
    says(c, 13.2, 0.35, "computed from the formulas")
