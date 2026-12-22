"""P2, Chapter 4, fig:why-cp-over-t. The area under C_p/T of ice is its entropy."""

from _p2_04 import WATER, ZERO_C, cp_ice, s_ice

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

assert f"{s_ice(15):.2f}" == "0.30" and f"{s_ice(ZERO_C):.2f}" == "37.95"
STRIP = cp_ice(205) / 205 * 10
assert f"{STRIP:.2f}" == "1.41" and f"{cp_ice(205):.2f}" == "28.89"


@figure("p2-04-cp-over-t", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The heat capacity of ice divided by the temperature, against the temperature. The curve rises from zero to a flat "
            "top of 0.16 near 70 kelvin and falls slowly to 0.14 at 273 kelvin. The area below is shaded and has 37.95 joules "
            "per mole and kelvin. One strip from 200 to 210 kelvin has 1.41, and the small corner below 15 kelvin has 0.30.")
def cp_over_t(c):
    pl.plot_frame(c, 0, 290, 0, 0.19, x="T", y="C_{p,\\mathrm{m}}/T", xunit="K", yunit="J/(mol\\,K^2)", xticks=(0, 50, 100, 150, 200, 273),
                  yticks=(0, 0.05, 0.10, 0.15), yticklabels=("0", "0.05", "0.10", "0.15"))
    curve = [(0, 0)] + [(t, cp_ice(t) / t) for t in range(1, 274)]
    c.polygon([*curve, (273, 0)], fill=tint(WATER, 0.8), color=None)
    c.polygon([*curve[:16], (15, 0)], fill=tint("accent", 0.35), color=None)
    c.polygon([(200, 0), *curve[200:211], (210, 0)], fill=tint(WATER, 0.35), color=WATER, width=0.7)
    c.path(curve, color=WATER, width=1.4)
    c.text((110, 0.085), "area = entropy", pos="above")
    c.text((110, 0.080), "37.95 J/(mol K)", pos="below")
    c.text((212, 0.05), "strip: 1.41", pos="right")
    c.text((17, 0.018), "0.30", pos="right", color="accent")
