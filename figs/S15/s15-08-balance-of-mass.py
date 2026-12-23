"""S15, Chapter 8, fig:yld-balance-of-mass. The parts that the workers found fill the promise."""

from _s15 import GREY, STRUT, page
from _s15_08 import M, MADE, STONE, lying

from chb.figlib import FULL, figure

LIME, RAW = 100 * M["CaO"] / M["CaCO3"], 8.0 * M["CaO"] / M["CaCO3"]
assert f"{LIME:.1f} {RAW:.1f}" == "56.0 4.5" and abs(50.4 + 4.5 + 1.1 - 56.0) < 1e-9
K = 0.21                                          # cm on the page for 1 kg


@figure("s15-08-balance-of-mass", size=(FULL, 1.75), kind="graph",
        alt="Two bars of equal length. The upper one is the promise, 56.0 kg of lime. The lower one has three parts: 50.4 kg on the scale, 4.5 kg of lime that is still limestone, and 1.1 kg of dust.")
def f(c):
    page(c, FULL, 1.75)
    lying(c, 0.8, 3.1, 0.85, [(56.0, None, "promised: 56.0 kg of lime")], K)
    at = lying(c, 0.8, 1.75, 0.85, [(50.4, MADE, "on the scale: 50.4 kg"), (4.5, STONE, "4.5 kg"), (1.1, "#111827", "")], K)
    c.text((11.0, 0.95), STRUT + "never became lime,", pos="left")
    c.text((11.0, 0.52), STRUT + "still in the stones", pos="left")
    c.segment(((at[1] + at[2]) / 2 - 0.1, 1.68), (10.9, 1.2), color=GREY, width=0.7)
    c.text((11.55, 0.95), STRUT + "dust:", pos="right")
    c.text((11.55, 0.52), STRUT + "1.1 kg", pos="right")
    c.segment(((at[2] + at[3]) / 2, 1.68), (12.2, 1.2), color=GREY, width=0.7)
