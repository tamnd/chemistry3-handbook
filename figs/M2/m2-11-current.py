"""M2 Chapter 11, Section 11.3: tilted hills, the chain from D to the conductivity, two slopes, a ruler of conductors and a line to read. The moving twin of the first one is interactive/tilted-hills."""

from _m2_11 import *
from chb.figlib import WIDE


@figure("m2-11-tilted-hills", size=(FULL, 2.55), aspect="auto", kind="energy-profile",
        alt="Left, a row of even hills: an ion hops to the left and to the right equally often. Right, the same hills tilted down to the right by a field: the hill at the right is a little lower and the one at the left a little higher, and the arrow to the right is thicker.")
def tilted(c):
    page(c, FULL, 2.55)
    w, h = 1.75, 1.9
    for x, tilt, name in ((1.0, 0.0, "no field"), (8.0, 0.42, "with a field")):
        y = 1.55 + 1.2 * tilt
        on = hill(c, x, y, w, h, n=3, tilt=tilt, ink=TEAL, width=2.4, ends=0.12)
        u = 1 + (0.0 if not tilt else 0.035)
        p = on(u)
        c.circle((p[0], p[1] + 0.19), 0.19, fill=tint(POS, 0.4), color=POS, width=1.0)
        top = max(on(0.5)[1], on(1.5)[1]) + 0.45
        c.arrow((p[0] + 0.15, top), (p[0] + 1.35, top), color=RED, width=1.6 if not tilt else 3.0)
        c.arrow((p[0] - 0.15, top), (p[0] - 1.35, top), color=BLUE, width=1.6)
        words(c, x + 1.5 * w, 0.4, name)
    c.segment((6.95, 0.4), (6.95, 6.0), color=PALE, width=0.8)
    c.arrow((9.7, 5.95), (11.9, 5.95), color=GREY, width=1.4)
    words(c, 12.1, 5.95, "field", "right", "mutedtext")
    note(c, 13.35, 5.4, "tilt drawn too large")


@figure("m2-11-from-d-to-current", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="Four boxes in a chain with arrows. How high is the hill gives the hops in a second. Hops and length of a step give the diffusion coefficient D. D and the charge give the speed in a field. Speed, charge and number of carriers give the conductivity.")
def chain(c):
    page(c, FULL, 1.45)
    boxes = ((1.65, ("hill", "$E_\\mathrm{m}$"), TEAL), (5.0, ("hops", "$\\Gamma$"), TEAL), (8.35, ("spreading", "$D$"), AMBER), (11.75, ("conductivity", "$\\kappa$"), ROSE))
    for x, rows, ink in boxes:
        card(c, x, 2.3, 2.3, 1.35, rows, ink, line=0.55)
    for x, t in ((3.33, "tries, heat"), (6.68, "step $s$"), (10.02, "$n$, $q$, $T$")):
        c.arrow((x - 0.44, 2.3), (x + 0.44, 2.3), color=EDGE, width=1.6)
        words(c, x, 0.95, t, colour="mutedtext")


TS = (1000, 900, 800, 700, 600, 550)


@figure("m2-11-two-slopes-read-again", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Log paper: conductivity times temperature of salt with 20 foreign ions in a million, against the temperature spaced as one over T. The line bends near 884 kelvin. The hot part is steep, 1.86 electronvolts, and the cold part is less steep, 0.80 electronvolts.")
def two(c):
    page(c, FULL, 3.0)
    at = plot(c, 1.6, 1.25, 8.6, 5.4, (0.92, 1.86), (-4, 2), [1000 / t for t in TS], range(-4, 3), "temperature in K", "$\\kappa T$ in S K/m", xwords=[str(t) for t in TS], ywords=[tens(k) for k in range(-4, 3)])
    def f(u):
        return math.log10(kappa(1000 / u, 2e-5) * 1000 / u)
    def pure(u):
        return math.log10(kappa(1000 / u, 0) * 1000 / u)
    curve(c, at, pure, 1000 / 1070, 1.56, GREY, 1.4, dash="dashed")
    curve(c, at, f, 1000 / 1070, 1.84, ROSE, 2.6)
    b = 1000 / 884
    c.circle(at(b, f(b)), 0.13, fill="white", color=ROSE, width=1.6)
    for y, ink, rows in ((5.75, ROSE, ("left of the bend:", "places and hops", "1.06 + 0.80 = 1.86 eV")), (2.9, TEAL, ("right of the bend:", "only hops", "0.80 eV"))):
        lines(c, 10.45, y, rows, "right", ink, 0.5)
    words(c, at(b, f(b))[0] + 0.25, at(b, f(b))[1] + 0.2, "884 K", "right")
    note(c, 1.6, 0.35, "model, 20 foreign ions in a million", "right")


SOLIDS = (("salt, 250 °C", 3.9e-7, 1.5, 1), ("salt, 400 °C", 2.0e-5, 0.9, 1), ("salt, 1000 K", 0.016, 2.1, 1), ("zirconia, 1000 K", 0.49, 2.7, 1), ("beta-alumina, 25 °C", 2.3, 3.3, 0),
          ("a silver iodide phosphate, 25 °C", 9.0, 2.6, 0), ("silver iodide, 420 K", 100, 1.9, 0), ("silver, 20 °C", 6.3e7, 0.9, 0))
LIQUIDS = (("purest water", 5.5e-6, -1.0), ("KCl, 0.01 mol/kg", 0.141, -1.9), ("sea water", 5.0, -1.0))


@figure("m2-11-ruler-of-conductors", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A line of powers of ten of the conductivity from 10 to the minus 7 to 10 to the 8 siemens per metre. Above it eight solids: salt at 250 degrees Celsius, at 400 degrees and at 1000 kelvin, zirconia at 1000 kelvin, beta-alumina, a silver iodide phosphate, silver iodide at 420 kelvin, and far to the right the metal silver. Below it three liquids: purest water, a potassium chloride solution, sea water.")
def ruler(c):
    page(c, FULL, 2.9)
    y = 2.75

    def at(v):
        return 0.75 + 0.81 * (math.log10(v) + 7)
    c.segment((0.5, y), (13.1, y), color="ink", width=1.0)
    for k in range(-7, 9):
        c.segment((at(10 ** k), y - 0.09), (at(10 ** k), y + 0.09), color="ink", width=0.8)
        if k % 2 == 0:
            c.text((at(10 ** k), y - 0.38), tens(k), pos="center", color="ink", gap=0)
    for name, v, h, model in SOLIDS:
        x, ink = at(v), GREY if v > 1e6 else ROSE if v > 1 else TEAL
        c.segment((x, y), (x, y + h), color=ink, width=1.0)
        dot(c, (x, y), ink, 0.1, bool(model))
        side = "left" if name.startswith(("zirconia", "beta", "salt, 1000", "silver, ")) else "right"
        words(c, x + (0.12 if side == "right" else -0.12), y + h, name, side, ink, size="footnotesize")
    for name, v, h in LIQUIDS:
        x = at(v)
        c.segment((x, y - 0.6), (x, y + h), color=BLUE, width=1.0)
        dot(c, (x, y), BLUE, 0.1)
        words(c, x + 0.12, y + h, name, "right", BLUE, size="footnotesize")
    words(c, 0.4, 6.75, "conductivity in S/m; solids above, liquids below", "right", "mutedtext")
    note(c, 13.35, 0.35, "rings: computed")


@figure("m2-11-check-take-the-hill", size=(WIDE, 2.35), aspect="auto", kind="graph",
        alt="Conductivity times temperature in powers of ten against 1000 over T. A straight line goes from 10 to the 3 at 1.0 to 1 at 2.0, and both ends have rings.")
def take(c):
    page(c, WIDE, 2.35)
    at = plot(c, 1.6, 1.2, 7.4, 3.9, (0.9, 2.1), (-1, 4), (1, 1.2, 1.4, 1.6, 1.8, 2), range(-1, 5), "1000 K / $T$", "$\\kappa T$ in S K/m", ywords=[tens(k) for k in range(-1, 5)])
    c.segment(at(1, 3), at(2, 0), color=TEAL, width=2.4)
    for p in ((1, 3), (2, 0)):
        dot(c, at(*p), TEAL, 0.12, True)
    note(c, 10.7, 5.6, "invented")
