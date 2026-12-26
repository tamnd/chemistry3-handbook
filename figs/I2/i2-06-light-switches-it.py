"""I2, Chapter 6, fig:spn-light-switches. A solid of iron(II) that green light turns from red-purple to white near 10 K."""

from _i2_06 import METAL, page, say
from chb.figlib import FULL, figure


@figure("i2-06-light-switches-it", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="Three cards. Card 1: at 80 kelvin, low spin, red-purple. An arrow, green light of 514 nanometres near 10 kelvin, leads to card 2: high spin, white, stays for days below 20 kelvin. An arrow, warmer, leads to card 3: low spin again, "
            "red-purple.")
def light_switches_it(c):
    page(c, FULL, 2.2)
    for k, (body, one, two, three) in enumerate((("#A83A7C", "low spin", "red-purple", "no single electron"), ("#FAFAF7", "high spin", "white", "stays for days below 20 K"), ("#A83A7C", "low spin", "red-purple", "as before"))):
        x = 2.0 + 4.72 * k
        c.polygon([(x - 0.9, 2.6), (x - 0.35, 3.5), (x + 0.5, 3.65), (x + 0.95, 2.95), (x + 0.6, 2.15), (x - 0.4, 2.05)], fill=body, color=METAL, width=1.2)
        say(c, x, 1.55, one, bold=True)
        say(c, x, 1.0, two)
        say(c, x, 0.45, three, small=True, hue="muted")
    for x, hue, one, two in ((4.36, "#15803D", "green light, 514 nm", "near 10 K"), (9.08, "#B45309", "no light", "warmer")):
        c.arrow((x - 1.0, 2.85), (x + 1.0, 2.85), color=hue, width=2.2)
        say(c, x, 4.75, one, small=True, hue=hue)
        say(c, x, 4.3, two, small=True, hue=hue)
