"""P3, Chapter 1, fig:zer-heat-leaves-the-hand. The heat that leaves one square centimetre of skin, on steel and on pine, from eq:zer-touch."""

from _p3 import STRUT
from _p3_01 import BETA_PINE, BETA_STEEL, flow

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STEEL, PINE = "series1", "series2"
assert round(flow(BETA_STEEL, 3) / flow(BETA_PINE, 3), 1) == 4.5


@figure("p3-01-heat-leaves-the-hand", size=(WIDE, 2.5), kind="graph", aspect="auto",
        alt="The flow of heat out of one square centimetre of skin against the time from 0.3 to 10 seconds. On steel it falls from 1.5 through 0.82 watts at 1 second to 0.26 watts at 10 seconds. "
            "On pine it falls from 0.33 through 0.18 to 0.06 watts. At each moment the steel takes 4.5 times as much.")
def leaves(c):
    ph.plot_frame(c, 0, 10, 0, 1.5, x="t", xunit="s", y=r"\text{heat flow}", yunit="W/cm^2", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.5, 1, 1.5))
    c.function(lambda t: flow(BETA_STEEL, t), 0.3, 10, color=STEEL)
    c.function(lambda t: flow(BETA_PINE, t), 0.3, 10, color=PINE, dash="dashed")
    for b, colour in ((BETA_STEEL, STEEL), (BETA_PINE, PINE)):
        c.point((1, flow(b, 1)), color=colour, r=2.4)
    c.text((1.25, 0.88), STRUT + "0.82 after 1 s", pos="right", color=STEEL, gap=1)
    c.text((1.1, 0.27), STRUT + "0.18", pos="right", color=PINE, gap=1)
    c.text((7.2, 0.42), STRUT + "stainless steel", color=STEEL)
    c.text((7.2, 0.17), STRUT + "soft pine", color=PINE)
