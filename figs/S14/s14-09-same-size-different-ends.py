"""S14, Chapter 9, fig:gec-same-size. Four pairs of molecules with equal electrons, on one scale of boiling points."""

from _s14 import PULL, page
from _s14_09 import celsius, deg

from chb.figlib import FULL, figure

# electrons; without ends: name in the table, formula; with ends: name, formula
FOUR = ((14, "nitrogen", "N$_2$", "carbon monoxide", "CO"), (18, "ethane", "C$_2$H$_6$", "fluoromethane", "CH$_3$F"),
        (26, "propane", "C$_3$H$_8$", "dimethyl ether", "CH$_3$OCH$_3$"), (16, "ethene", "C$_2$H$_4$", "formaldehyde", "CH$_2$O"))
GAIN = [round(celsius(b) - celsius(a)) for _, a, _, b, _ in FOUR]
assert GAIN == [4, 11, 17, 85]


@figure("s14-09-same-size-different-ends", size=(FULL, 2.5), kind="graph",
        alt="Four rows on a scale from -200 to 0 °C. With 14 electrons: N2 at -196 and CO at -192, a gain of 4 degrees. With 18: C2H6 at -89 and CH3F at -78, 11 degrees. "
            "With 26: C3H8 at -42 and CH3OCH3 at -25, 17 degrees. With 16: C2H4 at -104 and CH2O at -19, 85 degrees.")
def same(c):
    page(c, FULL, 2.5)
    at = lambda t: 3.1 + (t + 210) * 8.3 / 210  # noqa: E731
    for k, (electrons, a, fa, b, fb) in enumerate(FOUR):
        y, p, q = 5.35 - 1.12 * k, at(celsius(a)), at(celsius(b))
        c.text((0.15, y), f"{electrons} electrons", pos="right", gap=0, size="small")
        if q - p > 1:
            c.arrow((p + 0.1, y), (q - 0.12, y), color=PULL, width=1.8)
        c.circle((p, y), 0.1, color="ink", fill="white", width=1.0)
        c.circle((q, y), 0.1, color=PULL, fill=PULL, width=0.6)
        c.text((p - 0.2, y), fa, pos="left", gap=0, size="small")
        c.text((q + 0.2, y), fb, pos="right", gap=0, size="small")
        c.text(((p + q) / 2, y + 0.38), f"+{GAIN[k]} degrees", size="small", color=PULL)
    c.segment((at(-210), 1.05), (at(0), 1.05), width=0.9)
    for t in range(-200, 1, 50):
        c.segment((at(t), 1.05), (at(t), 0.93), width=0.9)
        c.text((at(t), 0.62), deg(t), size="small")
