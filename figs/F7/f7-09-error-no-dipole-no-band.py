"""F7, Chapter 9, fig:see-no-dipole. The wrong question looks at rest, the right one in the middle of a swing."""

import numpy as np
from _f7 import RIGHT, WRONG, page
from _f7_08 import ball_and_stick
from _f7_09 import AGAINST, LINE, STICKS, cross, hook, pull

from chb.figlib import FULL, figure


@figure("f7-09-error-no-dipole-no-band", size=(FULL, 2.5), kind="drawing",
        alt="Left, with a cross: carbon dioxide at rest. The two bonds pull in opposite directions, the sum is zero, and somebody concludes that there is no band. Right, with a hook: the same molecule with one bond long and one short. There is a dipole arrow, it changes, and there is a band.")
def ask(c):
    page(c, FULL, 2.5)
    c.segment((6.73, 0.4), (6.73, 6.0), color="light", width=1.0)
    for x, ok, title, words, end in ((3.36, False, "Has it a dipole moment?", "at rest: none", "so no band"), (10.1, True, "Does the dipole moment change?", "during the swing: yes", "a band at 2349")):
        (hook if ok else cross)(c, (x - 2.95, 5.75))
        c.text((x + 0.1, 5.75), title, size="small")
        places = np.array(LINE) + (0.3 * AGAINST if ok else 0)
        ball_and_stick(c, (0, 0, 1.2, (x, 4.1)), ["C", "O", "O"], places, STICKS, size=1.2)
        if ok:
            pull(c, (x, 3.05), (1, 0), 1.3)
        else:
            for s in (-1, 1):
                pull(c, (x + 0.75 * s, 3.05), (-s, 0), 0.9)
        c.text((x, 1.9), words, size="small")
        c.text((x, 1.0), end, color=RIGHT if ok else WRONG)
