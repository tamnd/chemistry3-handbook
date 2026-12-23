"""S15, Chapter 6, fig:lou-state-signs. The four signs for the state of a substance, each with a small box."""

from _s15 import MARK, page
from _s15_03 import turn_of
from _s15_06 import fm, mol, write

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s15-06-state-signs", size=(FULL, 1.75), kind="particles",
        alt="Four boxes. (s) solid: atoms of iron in rows, Fe(s). (l) liquid: molecules of water close together with no order, H2O(l). (g) gas: three molecules of carbon dioxide far apart, CO2(g). "
            "(aq) in water: a sodium ion and a chloride ion between molecules of water, NaCl(aq).")
def f(c):
    page(c, FULL, 1.75)
    names = (("(s)", "solid", "Fe(s)"), ("(l)", "liquid", "H2O(l)"), ("(g)", "gas", "CO2(g)"), ("(aq)", "in water", "NaCl(aq)"))
    for k, (sign, word, s) in enumerate(names):
        x = 0.3 + 3.3 * k
        v = ch.box(c, x, 1.0, x + 3.0, 3.5)
        c.text((x + 1.5, 3.95), rf"\textbf{{{sign}}} {word}", color=MARK)
        write(c, x + 1.5, 0.5, fm(s), "")
        if k == 0:
            ch.fill(c, v, {"Fe": 21}, r=0.21, state="solid")
        elif k == 1:
            ch.fill(c, v, {"H2O": 14}, r=0.16, state="liquid", seed=4)
        elif k == 2:
            for j, (u, w) in enumerate(((0.8, 2.8), (2.2, 2.3), (0.9, 1.5))):
                mol(c, x + u, w, "CO2", 0.18, turn_of(j))
        else:
            for j, (u, w) in enumerate(((0.45, 3.0), (1.3, 3.1), (2.1, 3.05), (2.6, 2.4), (0.4, 2.1), (1.5, 2.25), (0.5, 1.4), (1.35, 1.35), (2.55, 1.4))):
                mol(c, x + u, w, "H2O", 0.15, turn_of(j))
            for u, w, a in ((0.95, 2.55, "Na+"), (2.0, 1.75, "Cl-")):
                mol(c, x + u, w, a, 0.27, show="symbol")
