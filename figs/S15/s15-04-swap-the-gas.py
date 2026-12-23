"""S15, Chapter 4, fig:kar-swap-the-gas. Equal bottles with hydrogen, oxygen and carbon dioxide on a scale. The still picture of
interactive/swap-the-gas."""

from _s15 import MARK, page, pocket_scale
from _s15_04 import HYDROGEN, OXYGEN, RHO, bottle, words

from chb.figlib import FULL, figure

READ = {"H2": 0.0813, "O2": 1.292, "CO2": 1.784}  # g, as on the display
assert all(abs(RHO[g] - m) < 0.0006 for g, m in READ.items())
TIMES = {g: m / READ["H2"] for g, m in READ.items()}
assert [f"{t:.1f}" for t in TIMES.values()] == ["1.0", "15.9", "21.9"]


@figure("s15-04-swap-the-gas", size=(FULL, 2.3), kind="drawing",
        alt="Three equal bottles of one litre on three scales. Hydrogen: 0.0813 g, the gas to compare with. Oxygen: 1.292 g, 15.9 times as heavy. Carbon dioxide: 1.784 g, 21.9 times as heavy.")
def swap(c):
    page(c, FULL, 2.3)
    for x, g, name, colour in ((2.3, "H2", "hydrogen", HYDROGEN), (6.73, "O2", "oxygen", OXYGEN), (11.16, "CO2", "carbon dioxide", "#111827")):
        top = pocket_scale(c, x, 1.6, f"{READ[g]:g} g")
        bottle(c, x, top, 1.8, 2.9, colour=colour)
        words(c, x, 1.2, name)
        words(c, x, 0.55, "1 time" if g == "H2" else f"{TIMES[g]:.1f} times as heavy", color=MARK)
