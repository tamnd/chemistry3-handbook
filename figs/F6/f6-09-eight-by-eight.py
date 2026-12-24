"""F6, Chapter 9, fig:crd-eight-steps. The steps of weight between two neighbours of one family, computed from the weights of 1869."""

from _f6_09 import FULL, GREY, M, dot, figure, page, say

FAMILIES = (("Li", "Na", "K", "Rb", "Cs"), ("F", "Cl", "Br", "I"), ("O", "S", "Se", "Te"), ("N", "P", "As", "Sb"), ("C", "Si"), ("Mg", "Ca", "Sr", "Ba"))
X0, X1, FOOT = 1.0, 13.0, 0.95
STEPS = [(k, a, b, M[b] - M[a]) for k, f in enumerate(FAMILIES) for a, b in zip(f, f[1:], strict=False)]
assert len(STEPS) == 17


@figure("f6-09-eight-by-eight", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Six rows, one for each family, over a scale from 0 to 56. Black squares show the steps. In each row the steps between light neighbours are near 16: 16 for lithium to sodium, 16.5 for "
            "fluorine to chlorine. The later steps lie between 44 and 49.4. Nothing lies between 17 and 44. Dashed lines stand at the multiples of eight.")
def steps(c):
    page(c, FULL, 3.1)
    at = lambda v: X0 + (X1 - X0) * v / 56
    for v in range(0, 57, 8):
        c.segment((at(v), FOOT), (at(v), 7.65), color=GREY if v == 0 else "#B9C0CA", width=1.1 if v == 0 else 0.7, dash="solid" if v == 0 else "dashed")
        say(c, at(v), FOOT - 0.27, str(v), color=GREY)
    c.segment((at(0), FOOT), (at(56), FOOT), color=GREY, width=1.1)
    say(c, at(28), 0.22, "step in the weight of 1869", color=GREY)
    last = None
    for n, (k, a, b, step) in enumerate(STEPS):
        y = 7.1 - 1.08 * k
        first = last != k or n == 0
        up = first or not up
        last = k
        dot(c, at(step), y, "computed", r=0.085)
        say(c, at(step), y + (0.3 if up else -0.3), f"{a} to {b}")
