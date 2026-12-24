"""E2, Chapter 3: the radical OH. Its model beside water, the step with methane, how rare it is, and how long the gases last."""

from _e2_03 import (
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    STUFF,
    Plot,
    figure,
    math,
    mix,
    page,
    ten,
    tint,
    words,
)
from chb.figlib import models, molecules

COLOURS = "real"


@figure("e2-03-oh-model", size=(FULL, 2.1), kind="molecule-3d",
        alt="Left a ball and stick model of water: a red oxygen atom with two white hydrogen atoms. Right the radical OH: a red oxygen atom with one white hydrogen atom, and a dot beside the oxygen atom for the lone electron.")
def model(c):
    page(c, FULL, 2.1)
    models.molecule(c, molecules.structure("structures/water.yaml"), turn=0, tilt=0, scale=1.55, at=(3.6, 3.1))
    models.molecule(c, molecules.structure("structures/hydroxyl-radical.yaml"), turn=0, tilt=0, scale=1.55, at=(9.8, 2.9), xyz=[[-0.35, 0.0, 0], [0.4183, -0.5916, 0]])
    c.point((8.35, 3.75), color=INK, r=3.6)
    words(c, 8.1, 4.25, "one electron without a partner", pos="right", size=FINE)
    words(c, 3.6, 0.55, r"water, $\mathrm{H_2O}$")
    words(c, 9.8, 0.55, r"hydroxyl, $\mathrm{OH}$", STUFF)


@figure("e2-03-oh-takes-a-hydrogen", size=(FULL, 1.8), kind="mechanism",
        alt="The radical OH with a dot stands beside methane, drawn as H joined to CH3. Three half arrows: from the dot and from the bond between H and C to the place between O and H, and from this bond to the carbon atom. After the arrow of the reaction stand water and the radical CH3 with a dot.")
def takes(c):
    molecules.steps(c, molecules.mechanism("mechanisms/hydroxyl-radical-and-methane.yaml"), bond=1.25, letters=(3,))


def cube(c, x, y, a, fill, d=0.32):
    """A cube with the lower left corner of its front at (x, y) and the edge a."""
    s = d * a
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=fill, color=INK, width=0.9, layer=FILL)
    c.polygon([(x, y + a), (x + s, y + a + s), (x + a + s, y + a + s), (x + a, y + a)], fill=tint(fill, 0.4), color=INK, width=0.9, layer=FILL)
    c.polygon([(x + a, y), (x + a + s, y + s), (x + a + s, y + a + s), (x + a, y + a)], fill=tint(fill, 0.2), color=INK, width=0.9, layer=FILL)


@figure("e2-03-so-few", size=(FULL, 2.6), kind="story",
        alt="Five cubes in a row, each larger than the one before. A thousand molecules: nine of argon. A million: two of methane. A billion: 1900 of methane and no OH. A trillion: still no OH, most likely. Twenty trillion: one OH.")
def few(c):
    page(c, FULL, 2.6)
    data = ((0.55, "a thousand", ten(3), ("9 of argon",), INK), (0.8, "a million", ten(6), ("2 of methane",), INK), (1.05, "a billion", ten(9), ("1900 of", "methane"), INK),
            (1.3, "a trillion", ten(12), ("no OH,", "most likely"), GREY), (1.55, "twenty trillion", r"$2\times10^{13}$", (r"\textbf{one OH}",), STUFF))
    xs = (1.1, 3.65, 6.25, 8.9, 11.7)
    for k, (a, said, power, found, ink) in enumerate(data):
        x = xs[k] - 0.58 * a
        cube(c, x, 2.75, a, mix(STUFF, 0.75) if k == 4 else "#D6E0EE")
        words(c, xs[k], 6.05, said)
        words(c, xs[k], 5.5, power, COMPUTED)
        if k < 4:
            mid = (xs[k] + xs[k + 1]) / 2
            c.arrow((mid - 0.1, 3.05), (mid + 0.42, 3.05), color=GREY, width=1.2)
            words(c, mid + 0.05, 2.45, r"$\times\,1000$" if k < 3 else r"$\times\,20$", GREY, size=FINE)
        for j, line in enumerate(found):
            words(c, xs[k], 1.6 - 0.48 * j, line, ink)


GASES = (("nitrogen dioxide", 1.0e-11, 1), ("formaldehyde", 8.5e-12, -1), ("carbon monoxide", 2.1e-13, 1), ("ammonia", 1.6e-13, -1), ("ozone", 7.3e-14, 1))


@figure("e2-03-lifetimes-against-oh", size=(FULL, 3.6), kind="graph",
        alt="Residence time from one day to ten thousand days against the rate constant with OH from 10 to the minus 15 to 10 to the minus 10, both in powers of ten. Seven dots lie on a falling line: methane and hydrogen near five years, ozone 159 days, ammonia 72 days, carbon monoxide 55 days, formaldehyde and nitrogen dioxide a bit more than one day. An open ring for methane from models stands at 9.7 years.")
def clocks(c):
    page(c, FULL, 3.6)
    p = Plot(c, (1.7, 1.35, 13.1, 8.2), (-15, -10), (-0.3, 4.05))
    p.axes(range(-15, -9), range(5), "rate constant with OH, cm$^3$ per molecule and second", "residence time, days", fx=lambda v: ten(round(v)), fy=lambda v: f"{10 ** round(v):,}")
    for y in range(5):
        p.level(y, color=tint(GREY, 0.75), width=0.4, dash="solid")
    for x in range(-14, -10):
        p.upright(x, color=tint(GREY, 0.75), width=0.4, dash="solid")
    days = lambda k: 1 / (k * 1e6) / 86400
    ends = [math.log10(1 / 86400e6) - y for y in (4.05, -0.3)]
    p.points(ends, (4.05, -0.3), COMPUTED, 1.4)
    for name, k, side in GASES:
        x, y = math.log10(k), math.log10(days(k))
        p.dots([x], [y], 3.0, INK)
        t = days(k)
        said = f"{t / 365.25:.1f} years" if t > 1000 else f"{t:.0f} days" if t > 5 else f"{t:.1f} days"
        p.text(x + 0.09 * side, y + 0.14 * side, f"{name}, {said}", pos="right" if side > 0 else "left", size=FINE, halo=True)
    x, y = math.log10(6.4e-15), math.log10(days(6.4e-15))          # two gases on nearly the same place
    p.dots([x, math.log10(6.7e-15)], [y, math.log10(days(6.7e-15))], 3.0, INK)
    p.text(x + 0.15, y + 0.05, f"methane, {days(6.4e-15) / 365.25:.1f} years; hydrogen, {days(6.7e-15) / 365.25:.1f} years", pos="right", size=FINE, halo=True)
    y = math.log10(9.7 * 365.25)
    p.dots([x], [y], 3.4, STUFF, hollow=True)
    p.text(x + 0.15, y + 0.12, "methane, from the models: 9.7 years", STUFF, pos="right", size=FINE)
    for d, said in ((30.44, "a month"), (365.25, "a year")):
        p.level(math.log10(d), color=STUFF, width=0.7)
        p.text(-10.03, math.log10(d) + 0.13, said, STUFF, pos="left", size=FINE)
