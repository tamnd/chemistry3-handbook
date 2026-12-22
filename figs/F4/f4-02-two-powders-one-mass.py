"""F4, Chapter 2, fig:sym-two-powders. One mole of glucose and one mole of aspirin on two scales: the display is the same."""

import math

from _f4_signs import STRUT, mass, page, scale

from chb.figlib import FULL, figure

COLOURS = "real"
MASS = {f: mass(f) for f in ("C6H12O6", "C9H8O4")}
assert [round(m, 3) for m in MASS.values()] == [180.156, 180.159]


@figure("f4-02-two-powders-one-mass", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two kitchen scales with a dish of white powder on each. Under the left one stands one mole of grape sugar, under the "
            "right one one mole of aspirin. Both displays show 180.2 g.")
def two_powders_one_mass(c):
    page(c, FULL, 1.75)
    for x, name, f, high in ((3.4, "one mole of grape sugar", "C6H12O6", 0.95), (10.06, "one mole of aspirin", "C9H8O4", 1.12)):
        top = scale(c, x, 0.85, f"{MASS[f]:.1f} g")
        heap = [(x + 1.35 * u / 20, top + 0.3 + high * (0.5 + 0.5 * math.cos(math.pi * u / 20)) ** 0.8) for u in range(-20, 21)]
        c.path(heap, closed=True, fill="#FBFCFD", color="#64748B", width=0.9)
        for k in range(16):
            u = -0.8 + 1.6 * ((k * 7) % 16) / 15
            v = (0.5 + 0.5 * math.cos(math.pi * u / 1.35)) ** 0.8 * high * (0.25 + 0.6 * ((k * 5) % 16) / 15)
            c.circle((x + u, top + 0.33 + v), 0.03, n=12, fill="#94A3B8", color="#94A3B8", width=0.2)
        c.path([(x - 1.75, top + 0.52), (x - 1.45, top + 0.08), (x + 1.45, top + 0.08), (x + 1.75, top + 0.52)], width=1.1, fill="white")
        c.text((x, 0.35), STRUT + name)
