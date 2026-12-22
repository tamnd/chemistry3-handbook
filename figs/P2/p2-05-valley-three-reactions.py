"""P2, Chapter 5, fig:far-valley-three-reactions. Three valleys of G with the lowest point left, in the middle and at the edge."""

import math

from _p2_05 import MORE_O, RT, SPLIT, constant, of, valley

from chb.figlib import FULL, figure

ESTER = -RT * math.log(4)                              # K = 4 is measured (nernst1904)
CASES = ((r"\mathrm{N_2O_4 \rightleftharpoons 2\,NO_2}", of("dfG", SPLIT), (1, 0), (-1, 2), (-2, 5), 2, "0.19"),
         (r"\mathrm{acid + alcohol \rightleftharpoons ester + water}", ESTER, (1, 1, 0, 0), (-1, -1, 1, 1), (-10, 0), 5, "0.67"),
         (r"\mathrm{2\,NO + O_2 \rightleftharpoons 2\,NO_2}", of("dfG", MORE_O), (2, 1, 0), (-2, -1, 2), (-90, 0), 30, "0.9999"))
XS = [i / 1000 for i in range(1001)]


def lowest(case):
    return min((i / 100000 for i in range(100001)), key=lambda x: valley(case[1], case[2], case[3], x))


LOW = [lowest(k) for k in CASES]
assert [f"{x:.2f}" for x in LOW[:2]] == ["0.19", "0.67"] and f"{LOW[2]:.4f}" == "0.9999"
assert f"{1e4 * (1 - LOW[2]):.0f}" == "1" and constant(MORE_O) > 2e12


@figure("p2-05-valley-three-reactions", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three small graphs of the Gibbs energy against the part that has reacted. N2O4 into NO2: the lowest point is at "
            "0.19. Acid and alcohol into ester and water: at 0.67. NO and oxygen into NO2: the curve falls by 70 kilojoules and "
            "its lowest point lies at the right edge, at 0.9999.")
def valley_three_reactions(c):
    c.view(-0.35, 5.0, -0.34, 1.22)
    for i, (name, dg, start, change, (lo, hi), step, words) in enumerate(CASES):
        x0, w = i * 1.72, 1.36

        def to(x, g, x0=x0, w=w, lo=lo, hi=hi):
            return x0 + w * x, (g - lo) / (hi - lo)

        c.path([to(0, hi), to(0, lo), to(1, lo)], width=0.7)
        g = math.ceil(lo / step) * step
        while g <= hi:
            c.tick(to(0, g), (1, 0), 4)
            c.label(to(0, g), f"{g}", pos="left", gap=4)
            g += step
        for x in (0, 0.5, 1):
            c.tick(to(x, lo), (0, 1), 4)
            c.label(to(x, lo), f"{x:g}", pos="below", gap=5)
        c.curve([to(x, valley(dg, start, change, x)) for x in XS], color="accent")
        p = to(LOW[i], valley(dg, start, change, LOW[i]))
        c.point(p, r=2.8)
        c.text(p, words, pos="below left" if i == 2 else "above", gap=4)
        c.label((x0 + w / 2, 1.04), name, pos="above", gap=0)
    c.text((0, -0.22), "part that has reacted; $G$ from the start in kJ", pos="right", gap=0)
