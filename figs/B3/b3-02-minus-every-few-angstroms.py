"""B3, Chapter 2, fig:dhm-minus-lines. Two lines of phosphates, 2 nm apart, with a charge every 0.332 nm, in 0.01 and in 0.15 mol/L of salt. The band is the Debye length, to the scale of the helix. The ions are placed by chance, the positive ones more often near the lines."""

import math

import numpy as np
from _b3 import DNA, EDGE, page, tint
from _b3_01 import words
from _b3_02 import ion, minus_line
from _b3_numbers import RISE, WIDTH
from chb.figlib import FULL, figure

NM = 0.95                                             # cm for one nanometre
MID, HALF = 4.55, 3.55


def scatter(plus, minus, length, seed):
    """Places (x, y, sign) in a panel 6.4 wide; a positive ion is accepted with exp(-distance/length), a negative one with the rest."""
    rng, out = np.random.default_rng(seed), []
    for sign, count in (("+", plus), ("-", minus)):
        done = 0
        while done < count:
            x, y = rng.uniform(0.2, 6.2), rng.uniform(-HALF + 0.2, HALF - 0.2)
            far = min(abs(y - s * NM * WIDTH / 2) for s in (1, -1))
            if abs(y) < NM * WIDTH / 2 or far < 0.27 or any(math.hypot(x - a, y - b) < 0.33 for a, b, _ in out):
                continue
            near = math.exp(-far / NM / length)
            if rng.uniform() < (0.12 + near if sign == "+" else 1 - near):
                out.append((x, y, sign))
                done += 1
    return out


@figure("b3-02-minus-every-few-angstroms", size=(FULL, 3.55), aspect="auto", kind="particles",
        alt="Two panels with the same two lines of minus signs. In little salt a pale band reaches three nanometres out from the lines and fills the panel, and a few plus ions are spread in it. In much salt the band is only 0.8 nanometres wide. There are many ions, plus ones crowded at the lines and plus and minus ones mixed further away.")
def minus_lines(c):
    page(c, FULL, 3.55)
    for x0, salt, plus, minus, seed in ((0.1, 0.01, 16, 2, 5), (6.95, 0.15, 44, 26, 9)):
        length = 0.304 / math.sqrt(salt)
        c.rounded_rect(x0, MID - HALF, x0 + 6.4, MID + HALF, 0.12, fill="white", color=EDGE, width=0.9)
        for s in (1, -1):
            y = MID + s * NM * WIDTH / 2
            edge = min(HALF - 0.02, NM * (WIDTH / 2 + length))
            c.polygon([(x0 + 0.03, y), (x0 + 6.37, y), (x0 + 6.37, MID + s * edge), (x0 + 0.03, MID + s * edge)], fill=tint("#C2410C", 0.9), color=None)
        c.polygon([(x0 + 0.2, MID - NM), (x0 + 6.2, MID - NM), (x0 + 6.2, MID + NM), (x0 + 0.2, MID + NM)], fill=tint(DNA, 0.88), color=None)
        for s in (1, -1):
            minus_line(c, x0 + 0.2, x0 + 6.2, MID + s * NM * WIDTH / 2, RISE * NM)
        words(c, x0 + 3.2, MID, "the plates", colour=DNA)
        for x, y, sign in scatter(plus, minus, length, seed):
            ion(c, x0 + x, MID + y, sign)
        words(c, x0 + 3.2, 0.55, f"{'little' if salt < 0.1 else 'much'} salt, {salt:g} mol/L: {length:.1f} nm")
    c.segment((0.3, 8.6), (0.3 + NM, 8.6), color=EDGE, width=1.2)
    words(c, 0.45 + NM, 8.6, "1 nm", "right")
    c.polygon([(6.95, 8.45), (7.45, 8.45), (7.45, 8.75), (6.95, 8.75)], fill=tint("#C2410C", 0.8), color=None)
    words(c, 7.6, 8.6, "as far as a charge is felt", "right")
