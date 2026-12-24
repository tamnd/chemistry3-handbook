"""P7, Chapter 1, fig:mob-lab-forecast. The voltage for each milliampere between the inner strips."""

from _p7 import STRUT, page
from _p7_01 import names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

AREA = 0.060 * 0.026                         # m^2
LIQUIDS = (("thin vinegar", 0.0466, "#B45309", "dashed"), ("vinegar", 0.148, "#1D4ED8", "solid"), ("vinegar with salt", 1.4, "#0D9488", "dash dot"))


def volts(kappa, cm):
    """In mV for each mA, which is the same number as ohm."""
    return cm / 100 / (kappa * AREA)


assert [round(volts(k, 6), -1 if k < 1 else 0) for _, k, _, _ in LIQUIDS] == [830, 260, 27]


@figure("p7-01-lab-forecast", size=(FULL, 2.6), kind="graph",
        alt="Three straight lines from zero against the distance from 0 to 7 centimetres. At 6 centimetres thin vinegar has 830 "
            "millivolts for each milliampere, vinegar 260 and vinegar with salt 27. Dotted lines stand at 3 and 6 centimetres, the two "
            "distances of the lab.")
def forecast(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 7), (0, 1000), box=(1.4, 1.15, 9.6, 5.6))
    f.axes("", "", "", "", xticks=range(8), yticks=(0, 200, 400, 600, 800, 1000), over=0.2)
    names(c, f, "distance of the two inner strips in cm", "voltage in mV for each mA", up=0.3)
    for x in (3, 6):
        c.segment(f(x, 0), f(x, 1000), dash="dotted", width=1.0)
    for name, k, col, dash in LIQUIDS:
        f.curve(lambda x, k=k: volts(k, x), 0, 7, color=col, dash=dash, width=1.3)
        c.text(f(7, volts(k, 7)) + (0.3, 0.1 if k > 1 else 0), STRUT + name, pos="right", color=col, gap=0)
