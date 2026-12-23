"""S15, Chapter 12, fig:sig-three-views-drop. A drop of water on a scale in the three views."""

from _s15 import WATER, open_cup
from _s15_12 import N_A

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

assert f"{0.05 / 18.02 * N_A:.1e}" == "1.7e+21"


@figure("s15-12-three-views-drop", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="A drop of water in three views. What you see: a drop falls into a small cup on a pocket scale with the display 0.05 g. What the particles do: twelve molecules of water, close together with no order. "
            "What the symbols say: N is 0.05 divided by 20, times 6 times ten to the 23, about 1.5 times ten to the 21.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    see.rounded_rect(1.4, 1.6, 8.6, 3.5, 0.25, width=0.9, fill=tint("ink", 0.84))
    see.rounded_rect(2.6, 1.95, 7.4, 3.15, 0.12, width=0.6, fill="white")
    see.text((5.0, 2.55), "0.05 g")
    open_cup(see, 5.0, 3.6, w=5.0, h=1.9, level=0.1)
    see.path([(5.0, 7.7), (5.35, 6.95), (5.0, 6.6), (4.65, 6.95)], closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.5))
    see.text((5.0, 0.8), "one drop of water", pos="center")
    v = ch.box(do, 0.7, 2.2, 9.3, 7.7)
    ch.fill(do, v, {"H2O": 12}, r=0.42, state="liquid", seed=12)
    do.text((5.0, 1.2), "molecules of water", pos="center")
    symbols.label((5.0, 7.1), r"N = \frac{m}{M}\,N_{\mathrm{A}}", pos="center")
    symbols.label((5.0, 4.9), r"\approx \frac{0.05}{20} \times 6 \times 10^{23}", pos="center")
    symbols.label((5.0, 3.0), r"\approx 1.5 \times 10^{21}", pos="center", size="large")
    symbols.text((5.0, 1.2), "molecules", pos="center")
