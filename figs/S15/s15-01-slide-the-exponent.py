"""S15, Chapter 1, fig:gra-slide-the-exponent. Seven things on the line of lengths in metres, each at its nearest step.

The still picture of interactive/slide-the-exponent. The sizes in m: an atom about 1e-10; a virus 20 to 300 nm (Wikipedia, Virus); a hair 60 to
80 um (BioNumbers 114258); a grain of rice 5.3 to 7.0 mm (Nadvornikova 2018); a child of about 1 m; a football field 105 m; Mount Everest 8849 m.
"""

import math

from _s15 import GREY, MARK, WATER, page, powers
from _s15_01 import grain

from chb.figlib import FULL, figure, tint

THINGS = {"atom": (2e-10, -10), "virus": (1e-7, -7), "hair": (7e-5, -4), "rice": (6e-3, -2), "child": (1.0, 0), "field": (105, 2), "mountain": (8849, 4)}
assert all(round(math.log10(size)) == step for size, step in THINGS.values())


def person(c, x, y, h):
    """A child from the front, h cm high on the page."""
    c.circle((x, y + 0.86 * h), 0.13 * h, width=0.8, fill="white")
    c.segment((x, y + 0.73 * h), (x, y + 0.36 * h), width=1.2)
    c.path([(x - 0.17 * h, y), (x, y + 0.36 * h), (x + 0.17 * h, y)], width=1.2)
    c.path([(x - 0.22 * h, y + 0.5 * h), (x, y + 0.66 * h), (x + 0.22 * h, y + 0.5 * h)], width=1.2)


@figure("s15-01-slide-the-exponent", size=(FULL, 2.0), kind="graph",
        alt="A line of lengths in metres from 10 to the minus 10 to 10 to the 4 with seven small pictures: atom at minus 10, virus at minus 7, hair at minus 4, grain of rice at "
            "minus 2, child at 0, football field at 2 and the highest mountain at 4. Arrows mark six steps from atom to hair and six from hair to field.")
def lengths(c):
    page(c, FULL, 2.0)
    x = powers(c, 0.9, 12.4, 1.75, -10, 4, every=2)
    y = 2.9
    at = {name: x(10.0 ** step) for name, (_, step) in THINGS.items()}
    for name, words in (("atom", "atom"), ("virus", "virus"), ("hair", "hair"), ("rice", "rice"), ("child", "child"), ("field", "field"), ("mountain", "mountain")):
        c.segment((at[name], 1.8), (at[name], 2.3), color=MARK, width=0.8)
        c.text((at[name], 3.95), words, size="footnotesize")
    c.circle((at["atom"], y), 0.36, width=0.9, color=WATER, fill=tint(WATER, 0.8))
    c.circle((at["atom"], y), 0.05, width=0.5, fill="ink")
    c.polygon([(at["virus"] + 0.33 * math.cos(math.radians(60 * k + 30)), y + 0.33 * math.sin(math.radians(60 * k + 30))) for k in range(6)], width=0.9, fill=tint("#7C3AED", 0.8), color="#7C3AED")
    c.path([(at["hair"] - 0.25, y - 0.4), (at["hair"] - 0.1, y - 0.1), (at["hair"] + 0.05, y + 0.1), (at["hair"] + 0.1, y + 0.5)], width=1.6, color="#78350F", smooth=True)
    grain(c, at["rice"], y, 15, 0.7)
    person(c, at["child"], y - 0.42, 0.9)
    a = at["field"]
    c.path([(a - 0.52, y - 0.33), (a + 0.52, y - 0.33), (a + 0.52, y + 0.33), (a - 0.52, y + 0.33)], closed=True, width=0.8, color="#15803D", fill=tint("#15803D", 0.75))
    c.segment((a, y - 0.33), (a, y + 0.33), width=0.6, color="#15803D")
    c.circle((a, y), 0.12, width=0.6, color="#15803D")
    a = at["mountain"]
    c.path([(a - 0.6, y - 0.4), (a - 0.12, y + 0.42), (a + 0.1, y + 0.2), (a + 0.22, y + 0.28), (a + 0.6, y - 0.4)], closed=True, width=0.9, color=GREY, fill=tint(GREY, 0.7))
    for a, b in (("atom", "hair"), ("hair", "field")):
        c.arrow((at[a] + 0.08, 0.7), (at[b] - 0.08, 0.7), color=MARK, width=1.1, both=True)
        c.text(((at[a] + at[b]) / 2, 0.62), "six steps", pos="below", color=MARK, gap=2)
    c.text((12.95, 1.25), "m", size="footnotesize")
    c.text((0.2, 4.6), "each thing at its nearest step", pos="right", color="mutedtext", size="footnotesize")
