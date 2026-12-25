"""P7, Chapter 11, fig:imp-check-who-is-slow. Three spectra on one scale for a question."""

from _p7 import page
from _p7_11 import STRUT, impedance, plane, sweep, trace

from chb.figlib import FULL, MARK, figure

CASES = (("A", 5, 10, 142, 0.93), ("B", 5, 60, 5, 0.05), ("C", 40, 5, 10, 0.05))       # liquid, step, walk; the slowest wave in Hz


def parts(liquid, step, walk):
    """The liquid, the step and the level part of the walk at 1 Hz."""
    return [liquid, step, walk / (2 * 3.141592653589793) ** 0.5]


assert [max(range(3), key=lambda k, p=parts(*q[1:4]): p[k]) for q in CASES] == [2, 1, 0]


@figure("p7-11-check-who-is-slow", size=(FULL, 2.15), kind="graph",
        alt="Three spectra with the same scale in ohm square centimetres, each with a dot at 1 hertz. A: a small arc at the left and a long line at 45 degrees; the dot is far out at 72 and 58. "
            "B: a large arc from 5 to 65; the dot is at its right foot. C: a small arc and a short line around 45, far from the corner; the dot is at 49 and 4.")
def slow(c):
    page(c, FULL, 2.15)
    for k, (name, liquid, step, walk, end) in enumerate(CASES):
        f = plane(c, 0.85 + 4.45 * k, 1.2, 0.0445, (0, 80), (0, 64), (0, 20, 40, 60), (0, 20, 40, 60), words=False)
        c.text((f(38, 0)[0], 0.55), STRUT + r"$Z'$, ohm cm²")
        c.text((f(0, 0)[0] + 0.55, 4.7), STRUT + r"$-Z''$, ohm cm²")
        trace(c, f, [impedance(nu, liquid, step, 20e-6, walk) for nu in sweep(1e6, end, 500)], width=1.5)
        z = impedance(1, liquid, step, 20e-6, walk)
        c.circle(f(z.real, -z.imag), 0.09, color="ink", fill="ink", width=0.4, layer=MARK)
        c.text((f(8, 0)[0], f(0, 53)[1]), STRUT + r"\textbf{" + name + "}")
