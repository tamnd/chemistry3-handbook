"""F3, Chapter 2, fig:usi-a-litre-of-fuel. A litre of water between a litre of the real fuel and a litre of the fuel of the sum."""

from _f3_02 import GOOD, KG_PER_L, LATER, POINT, tint

from chb.figlib import WIDE, figure

BOXES = ((KG_PER_L, "0.80 kg", "the fuel", LATER), (1.0, "1.00 kg", "water", GOOD), (13597 / 7682, "1.77 kg", "the fuel of the sum", POINT))
assert [f"{m:.2f} kg" for m, *_ in BOXES] == [words for _, words, *_ in BOXES]
SURFACE, EDGE = 0.0, 2.0


@figure("f3-02-a-litre-of-fuel", size=(WIDE, 2.0), kind="drawing",
        alt="A tank of water with three cubes of one litre. The litre of fuel, 0.80 kilograms, floats with a fifth of it above the surface. The litre of "
            "water, 1.00 kilogram, hangs just below the surface. The litre of 1.77 kilograms, the fuel of the sum, lies on the bottom.")
def a_litre_of_fuel(c):
    left, right, floor = -2.5, 15.5, -4.4
    c.polygon([(left, floor), (right, floor), (right, SURFACE), (left, SURFACE)], color=None, fill=tint(GOOD, 0.88))
    c.segment((left, SURFACE), (right, SURFACE), color=GOOD, width=1.0)
    c.path([(left, 1.0), (left, floor), (right, floor), (right, 1.0)], width=1.2)
    for k, (mass, words, name, colour) in enumerate(BOXES):
        x = 5.4 * k
        low = SURFACE - EDGE * mass if mass < 1 else (SURFACE - EDGE - 0.15 if mass == 1.0 else floor)     # it floats, hangs, or sinks
        c.polygon([(x, low), (x + EDGE, low), (x + EDGE, low + EDGE), (x, low + EDGE)], color=colour, width=1.1, fill=tint(colour, 0.7))
        c.text((x + EDGE / 2, low + EDGE / 2), words, pos="center", color=colour, size="footnotesize")
        c.text((x + EDGE / 2, 0.85), name, pos="center", color=colour)
