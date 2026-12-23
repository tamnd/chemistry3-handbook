"""S13, Chapter 5, fig:fla-up-first-then-down. First a hit lifts the electron, then it drops and light leaves."""

from _s13 import electron, page
from _s13_05 import INK, ripple, step

from chb.figlib import FULL, figure, tint

GAS = "#6B7280"


@figure("s13-05-up-first-then-down", size=(FULL, 2.3), kind="drawing",
        alt="Three pictures of the same two steps. One: the electron is on the lower step, and a fast grey molecule comes from the left. Two: the electron is on the upper step, and the molecule leaves more slowly. "
            "Three: the electron drops, and a yellow packet of light leaves to the right.")
def three(c):
    page(c, FULL, 2.3)
    lo, hi = 1.75, 4.1
    for i, (head, words) in enumerate((("1  A hit", "energy comes in"), ("2  Up", "the atom has it"), ("3  Down", "light takes it away"))):
        x = 0.35 + 4.45 * i
        step(c, x + 1.0, x + 3.2, lo)
        step(c, x + 1.0, x + 3.2, hi)
        c.text((x + 2.1, 5.2), rf"\strut \textbf{{{head}}}", gap=0)
        c.text((x + 2.1, 0.75), rf"\strut {words}", gap=0)
        if i:
            c.segment((x - 0.25, 0.6), (x - 0.25, 5.3), color="light", width=0.8)
    x = 0.35
    electron(c, x + 2.1, lo + 0.13)
    c.circle((x + 0.35, 2.9), 0.24, color=GAS, fill=tint(GAS, 0.6), width=0.8)
    c.arrow((x + 0.65, 2.9), (x + 1.75, 2.9), color=GAS, width=1.8)
    x += 4.45
    electron(c, x + 2.1, hi + 0.13)
    c.arrow((x + 2.1, lo + 0.1), (x + 2.1, hi - 0.06), color="ink", width=1.4)
    c.circle((x + 2.85, 2.9), 0.24, color=GAS, fill=tint(GAS, 0.6), width=0.8)
    c.arrow((x + 3.13, 2.9), (x + 3.6, 2.9), color=GAS, width=1.2)
    x += 4.45
    electron(c, x + 2.1, lo + 0.13)
    c.arrow((x + 2.1, hi - 0.06), (x + 2.1, lo + 0.34), color="ink", width=1.4)
    ripple(c, (x + 2.45, 2.9), (x + 4.15, 2.9), INK["yellow"], waves=4, high=0.14, width=1.6)
