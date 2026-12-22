"""F3, Chapter 2, fig:usi-seven-constants. The seven base units with their constants, and which unit needs which."""

from _f3_02 import COUNT, GOOD, POINT, tint

from chb.figlib import FULL, figure

UNITS = {"s": (0, 1.2, r"\Delta\nu_{Cs}", "second"), "mol": (0, -1.2, r"N_A", "mole"), "m": (5.2, 1.2, "c", "metre"),
         "A": (5.2, -1.2, "e", "ampere"), "kg": (10.4, 1.2, "h", "kilogram"), "K": (15.6, 1.2, "k", "kelvin"),
         "cd": (15.6, -1.2, r"K_{cd}", "candela")}
NEEDS = (("s", "m"), ("s", "A"), ("m", "kg"), ("kg", "K"), ("kg", "cd"))


@figure("f3-02-seven-constants", size=(FULL, 2.3), kind="drawing",
        alt="Seven boxes, each with a unit and its constant. The second has the caesium frequency, the metre the speed of light c, the "
            "kilogram the Planck constant h, the ampere the charge e, the kelvin the Boltzmann constant k, the mole the Avogadro "
            "constant, the candela the constant K cd. Arrows go from the second to the metre and the ampere, from the metre to the "
            "kilogram, and from the kilogram to the kelvin and the candela. No arrow touches the mole.")
def seven_constants(c):
    for a, b in NEEDS:
        (xa, ya, *_), (xb, yb, *_) = UNITS[a], UNITS[b]
        c.arrow((xa + 1.62, ya + (0 if ya == yb else -0.35)), (xb - 1.62, yb + (0 if ya == yb else 0.2)), color="muted", width=1.2)
    for key, (x, y, constant, name) in UNITS.items():
        colour = COUNT if key == "mol" else GOOD
        c.rounded_rect(x - 1.5, y - 0.75, x + 1.5, y + 0.75, 0.15, color=colour, width=0.9, fill=tint(colour, 0.82))
        c.text((x, y + 0.32), f"{name}, {key}", pos="center", color=colour)
        c.label((x, y - 0.33), constant, pos="center", color=POINT)
