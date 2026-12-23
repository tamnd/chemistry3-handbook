"""P3, Chapter 5, fig:low-size. The entropy of gases at 25 degrees against the mass of one mole, on a scale of equal factors."""

import math

from _p3_05 import HEAT, WORK, R, curve, dot, draw, page, physics, top, words

from chb.figlib import FULL, figure

NOBLE = (("He", 4.0026, 126.153), ("Ne", 20.180, 146.328), ("Ar", 39.95, 154.846), ("Kr", 83.798, 164.085), ("Xe", 131.29, 169.685))
OTHER = ((r"H_2", 2.016, 130.680), (r"NH_3", 17.031, 192.77), (r"N_2", 28.014, 191.609), (r"O_2", 31.998, 205.152), (r"HCl", 36.46, 186.902),
         (r"CO_2", 44.009, 213.785), (r"SO_2", 64.06, 248.223), (r"Cl_2", 70.90, 223.081))


@figure("p3-05-entropy-and-size", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Entropy of 13 gases against molar mass on a scale of equal factors. Helium, neon, argon, krypton and xenon lie on a straight line from 126 to 170. Hydrogen, ammonia, nitrogen, oxygen, hydrogen chloride, carbon "
            "dioxide, sulfur dioxide and chlorine lie above the line.")
def size(c):
    page(c, FULL, 3.2)
    f = physics.Frame(c, (math.log10(1.6), math.log10(200)), (100, 262), box=(1.2, 1.1, 12.9, 7.2))
    ticks = (2, 5, 10, 20, 50, 100, 200)
    f.axes("", "", "", "", xticks=[math.log10(m) for m in ticks], xticklabels=[str(m) for m in ticks], yticks=(100, 125, 150, 175, 200, 225, 250))
    start = NOBLE[0]

    def line(u):
        return start[2] + 1.5 * R * (u * math.log(10) - math.log(start[1]))

    draw(c, f, curve(line, math.log10(1.6), math.log10(200), 3), WORK, 1.3, "dashed")
    for name, m, s in NOBLE:
        assert abs(line(math.log10(m)) - s) < 0.06, (name, line(math.log10(m)), s)
        dot(c, f(math.log10(m), s), WORK, 0.1)
        words(c, *(f(math.log10(m), s) + (0.1, -0.38)), rf"$\mathrm{{{name}}}$", WORK)
    for name, m, s in OTHER:
        assert s > line(math.log10(m)) + 5
        dot(c, f(math.log10(m), s), HEAT, 0.1)
        words(c, *(f(math.log10(m), s) + (-0.17 if name in ("NH_3", "O_2", "SO_2", "CO_2") else 0.17, 0.12)), rf"$\mathrm{{{name}}}$", HEAT, pos="left" if name in ("NH_3", "O_2", "SO_2", "CO_2") else "right")
    words(c, *f(math.log10(8), 121), r"line: $\frac{3}{2}R\ln M$", WORK)
    top(c, 7.75, r"$S_\mathrm{m}^\circ$ \strut in J/(mol K)")
    words(c, 7.0, 0.35, "mass of one mole in g")
