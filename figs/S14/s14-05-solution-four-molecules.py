"""S14, Chapter 5, fig:une-solution-four-molecules. The arrows of the four molecules, and the sum where one is left."""

import numpy as np
from _s14 import page
from _s14_05 import MARK, lean, words
from _s14_05b import FOUR
from _s14_06 import shape
from chb.figlib import FULL, figure


@figure("s14-05-solution-four-molecules", size=(FULL, 1.95), kind="molecule-3d",
        alt="The four molecules with an arrow beside each bond, from the minus end to the plus end. In CF4 and CS2 the arrows cancel. In CHF3 a thick "
            "arrow points up beside the molecule, from F to H. In OF2 a thick arrow points up beside the molecule, from the F side to O.")
def four(c):
    page(c, FULL, 1.95)
    for k, (name, middle, ends, orders, turn, tilt, places, d) in enumerate(FOUR):
        x = (1.8, 5.05, 8.6, 11.6)[k]
        ways = [1 if lean(middle, e) < 0 else -1 if lean(middle, e) > 0.1 else 0 for e in ends]
        total = shape(c, len(ends), 0, places=places[:len(ends)], turn=turn, tilt=tilt, scale=0.95, at=(x, (2.95, 2.95, 2.95, 3.35)[k]), centre=middle, ends=ends, orders=orders,
                      bond=1.25 if k != 2 else 1.2, arrows=ways, gap=0.42, total=((x + (1.35 if k == 1 else 1.5), 2.6), 0.55))
        c.label((x, 1.1), rf"\mathrm{{{name}}}", pos="center")
        words(c, (x, 0.48), "zero" if d == 0 else f"a sum: {d:.2f} D", size="footnotesize", colour="ink" if d == 0 else MARK)
        assert (np.linalg.norm(total) > 0.05) == (d > 0), name
