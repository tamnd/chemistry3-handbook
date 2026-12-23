"""P3, Chapter 1, fig:zer-three-scales. Kelvin, Celsius and Fahrenheit side by side, for the same baths."""

from _p3 import STRUT, page
from _p3_01 import GREY

from chb.figlib import WIDE, figure, tint

W, H = WIDE + 0.3, 3.3
BATHS = (("boiling water", 373.12, "373.12", "99.97", "211.95"), ("your body", 310.15, "310", "37", "98.6"), ("melting ice", 273.15, "273.15", "0", "32"),
         ("frozen argon melts", 83.8058, "83.81", "−189.34", "−308.82"), ("nothing left to take away", 0.0, "0", "−273.15", "−459.67"))
for _, k, _, cel, fahr in BATHS:
    a = k - 273.15
    assert abs(a - float(cel.replace("−", "-"))) < 0.6 and abs(1.8 * a + 32 - float(fahr.replace("−", "-"))) < 0.7


@figure("p3-01-three-scales", size=(W, H), kind="drawing",
        alt="Three upright scales side by side: kelvin, degrees Celsius, degrees Fahrenheit. Boiling water: 373.12, 99.97 and 211.95. Your body: 310, 37 and 98.6. Melting ice: 273.15, 0 and 32. "
            "Frozen argon melts: 83.81, minus 189.34 and minus 308.82. Nothing left to take away: 0, minus 273.15 and minus 459.67. Only the kelvin scale has its zero at the lowest point.")
def scales(c):
    page(c, W, H)
    lo, hi = 0.75, 7.3

    def up(k):
        return lo + (hi - lo) * k / 400

    xs = (5.2, 7.6, 10.0)
    for x, name in zip(xs, ("K", "°C", "°F"), strict=True):
        c.rounded_rect(x - 0.16, lo - 0.02, x + 0.16, hi, 0.05, color=GREY, width=0.8, fill=tint(GREY, 0.9))
        c.text((x, hi + 0.5), STRUT + name)
    for name, k, *values in BATHS:
        y = up(k)
        c.path([(4.55, y), (xs[-1] + 0.16, y)], color="light", width=0.6, layer=0)
        c.text((4.45, y), STRUT + name, pos="left", gap=0, color="ink")
        for x, v in zip(xs, values, strict=True):
            zero = v == "0"
            c.segment((x - 0.16, y), (x + 0.16, y), color="#BE123C" if zero else "ink", width=2.2 if zero else 1.2)
            c.text((x + 0.26, y + 0.02), STRUT + v, pos="right", gap=0, color="#BE123C" if zero else "ink", halo=True)
