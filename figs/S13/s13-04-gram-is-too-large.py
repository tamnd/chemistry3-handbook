"""S13, Chapter 4, fig:iso-gram-is-too-large. The mass of one atom of gold in grams, with all its zeros."""

from _s13 import page
from _s13_04 import ISO, U

from chb.figlib import FULL, figure, tint

GRAM = ISO["Au"][0][1] * U * 1e3
DIGITS = f"{GRAM:.24f}"
assert DIGITS == "0.000000000000000000000327" and len(DIGITS.split(".")[1]) - 3 == 21


@figure("s13-04-gram-is-too-large", size=(FULL, 1.75), kind="drawing",
        alt="A long strip with the mass of one atom of gold in grams: zero, a point, then 21 zeros, then 327. A bracket under the zeros "
            "says 21 zeros. Under the strip the same mass in the new unit: 196.97 u.")
def zeros(c):
    page(c, FULL, 1.75)
    x0, x1, y0, y1 = 0.9, 12.55, 2.15, 3.35
    c.rounded_rect(x0, y0, x1, y1, 0.1, color="ink", width=1.0, fill=tint("#CA8A04", 0.86))
    groups = [DIGITS[2 + 3 * k:5 + 3 * k] for k in range(8)]
    c.label((1.55, 2.75), "0.", pos="center", size="large", tick=True)
    for k, g in enumerate(groups):
        c.label((2.4 + 1.18 * k, 2.75), g, pos="center", size="large", tick=True, color="#BE123C" if k == 7 else "ink")
    c.text((11.9, 2.75), "g", pos="center", size="large")
    a, b = 1.95, 10.05
    c.path([(a, 2.0), (a, 1.8), (b, 1.8), (b, 2.0)], color="muted", width=0.8)
    c.text(((a + b) / 2, 1.8), "21 zeros after the point", pos="below", color="mutedtext")
    c.text((6.73, 3.95), "one atom of gold", pos="center")
    c.text((6.73, 0.55), "the same atom in the unit of this chapter: 196.97 u", pos="center")
