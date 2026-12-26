"""F7, Chapter 9, fig:see-three-lines. Infrared rows are u, Raman rows are g, and a vibration has one sign."""

from _f7 import INVERSION, page
from _f7_08 import square, tint
from _f7_09 import INFRARED, RAMAN, cross, lights

from chb.figlib import FULL, figure


@figure("f7-09-exclusion-in-three-lines", size=(FULL, 2.8), kind="drawing",
        alt="Three pictures. Line 1: x, y and z become minus x, minus y and minus z under the inversion, so infrared light has the sign minus 1 and the letter u. Line 2: x squared and x y stay, so Raman light has the sign plus 1 and the letter g. Line 3: one vibration has one sign. It goes into the box u or into the box g, and a box for both does not exist.")
def three(c):
    page(c, FULL, 2.8)
    for g in ("C2h", "D2h", "D4h", "Oh"):
        a, b = lights(g)
        assert all("u" in r for r in a) and all("g" in r for r in b)
    for k, (light, color, lines, value, letter) in enumerate((("infrared", INFRARED, ("x \\to -x", "y \\to -y", "z \\to -z"), "-1", "u"),
                                                              ("Raman", RAMAN, ("x^2 \\to x^2", "xy \\to xy", "z^2 \\to z^2"), "+1", "g"))):
        x = 2.0 + 4.2 * k
        c.text((x, 6.65), f"line {k + 1}", size="small", color="mutedtext")
        square(c, (x - 1.6, 0.7), (x + 1.6, 6.25), color=color, fill=tint(color, 0.9), width=1.2)
        c.text((x, 5.75), light, color=color)
        for j, words in enumerate(lines):
            c.label((x, 4.95 - 0.7 * j), words, pos="center")
        c.text((x, 2.75), "sign under", size="small")
        c.text((x, 2.3), "the inversion:", size="small")
        c.label((x, 1.7), value, pos="center")
        c.text((x, 1.15), f"letter {letter}", color=INVERSION)
    x = 10.95
    c.text((x, 6.65), "line 3", size="small", color="mutedtext")
    square(c, (x - 1.3, 5.05), (x + 1.3, 6.25), color="ink", fill="white", width=1.2)
    c.text((x, 5.9), "one vibration,", size="small")
    c.text((x, 5.4), "one sign", size="small")
    for s, color, letter, light in ((-1, INFRARED, "u", "infrared"), (1, RAMAN, "g", "Raman")):
        at = x + 1.25 * s
        c.arrow((x + 0.6 * s, 4.95), (at, 4.15), color="ink", width=1.6)
        square(c, (at - 0.9, 2.85), (at + 0.9, 4.05), color=color, fill=tint(color, 0.82), width=1.2)
        c.text((at, 3.75), letter)
        c.text((at, 3.2), light, size="small", color=color)
    c.text((x, 4.3), "or", size="small")
    c.path([(x - 1.3, 0.9), (x + 1.3, 0.9), (x + 1.3, 2.0), (x - 1.3, 2.0)], closed=True, color="muted", width=1.0, dash="dashed")
    c.text((x - 0.2, 1.45), "both", color="mutedtext")
    cross(c, (x + 0.75, 1.45), 0.22)
