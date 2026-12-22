"""P1, Chapter 14, fig:sti-heat-and-boiling. The heat of boiling against the boiling point in kelvin, for 41 substances."""

from _p1_14 import BOIL, HOT, PULL, heat, kelvin

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NAMED = {"water": ("right", "water"), "ethanol": ("left", "ethanol"), "ammonia": ("above left", "ammonia"),
         "methanol": ("left", "methanol"), "hydrogen fluoride": ("right", "hydrogen fluoride"), "argon": ("above left", "argon"),
         "nonane": ("above right", "nonane"), "dimethyl ether": ("below right", "dimethyl ether"),
         "methane": ("below right", "methane")}
SET = [n for n, r in BOIL.items() if r[3] is not None]
SLOPE = 85e-3                                           # kJ/(mol K), the line of the text
LOWER, UPPER = 72e-3, 90e-3
OFF = [n for n in SET if not LOWER <= heat(n) / kelvin(n) <= UPPER]
assert set(OFF) == {"water", "ethanol", "methanol", "ammonia", "formaldehyde", "fluoromethane", "hydrogen fluoride", "helium"}


@figure("p1-14-heat-and-boiling", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the heat of boiling against the boiling point in kelvin. Most points lie close to a line through "
            "zero, from helium at 4 kelvin to nonane at 424 kelvin and 38 kilojoules per mole. Ammonia, methanol, ethanol "
            "and water lie above it. Hydrogen fluoride lies far below it.")
def heat_and_boiling(c):
    f = ph.Frame(c, (0, 450), (0, 45))
    f.axes(r"T_\mathrm{b}", r"\Delta H", r"\mathrm{K}", r"\mathrm{kJ/mol}", xticks=range(0, 401, 100), yticks=range(0, 41, 10), grid=False)
    c.path([f(0, 0), f(440, 440 * SLOPE)], color="muted", width=0.9, dash="dashed")
    for n in SET:
        colour = PULL if n in ("water", "ethanol", "methanol", "ammonia") else HOT if n == "hydrogen fluoride" else "ink"
        f.point(kelvin(n), heat(n), color=colour)
        if n in NAMED:
            pos, words = NAMED[n]
            c.text(f(kelvin(n), heat(n)), words, pos=pos, color=colour, gap=3)
