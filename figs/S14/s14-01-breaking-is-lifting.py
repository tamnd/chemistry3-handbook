"""S14, Chapter 1, fig:tie-breaking-is-lifting. Out of the valley by hand, and back in with a push to a third particle."""

from _s14_01 import PASSER, PRICE, PULL, PUSH, hydrogen, page, tint, two_atoms, well

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COST = f"{PRICE['H-H']:.1f}"


@figure("s14-01-breaking-is-lifting", size=(FULL, 2.35), kind="graph",
        alt="Two pictures of one valley. On the left an arrow goes up out of the valley: breaking the bond costs 4.5 eV, and two single atoms are left. On the "
            "right an arrow goes down into the valley: making the bond gives 4.5 eV, and a grey particle carries the energy away.")
def lifting(c):
    page(c, FULL, 2.35)
    for k, (head, words, colour) in enumerate((("breaking", f"costs {COST} eV", PUSH), ("making", f"gives {COST} eV", PULL))):
        x = 0.3 + 6.8 * k
        f = ph.Frame(c, (0, 300), (-5.2, 0.9), box=(x, 0.6, x + 3.75, 5.0))
        c.path([f(0, -5.2), f(300, -5.2)], color="ink", width=0.7, arrow="->")
        c.path([f(0, -5.2), f(0, 0.9)], color="ink", width=0.7, arrow="->")
        well(f, hydrogen, 36, 300)
        a, b = f(74, -4.45), f(74, 0)
        c.arrow(*((a, b) if k == 0 else (b, a)), color=colour, width=2.0)
        two_atoms(c, x + 5.2, 1.5, 74, symbols=None, scale=0.0085)
        two_atoms(c, x + 5.2, 4.1, 145, symbols=None, scale=0.0085)
        c.arrow(*(((x + 5.2, 2.1), (x + 5.2, 3.5)) if k == 0 else ((x + 5.2, 3.5), (x + 5.2, 2.1))), color=colour, width=1.6)
        c.text(f(95, 0.35), rf"\textbf{{{head}}} {words}", pos="above right", color=colour)
        if k:
            c.circle((x + 3.3, 1.35), 0.2, color=PASSER, fill=tint(PASSER, 0.6), width=0.8)
            c.arrow((x + 3.3, 1.62), (x + 3.3, 2.6), color=PASSER, width=1.6)
    c.label((0.3 + 1.9, 0.28), "d", pos="center")
    c.label((7.1 + 1.9, 0.28), "d", pos="center")
