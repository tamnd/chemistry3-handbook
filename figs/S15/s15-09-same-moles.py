"""S15, Chapter 9, fig:mlr-same-moles. Moles, volume and concentration before and after, as three pairs of bars."""

from _s15 import MARK, page
from _s15_09 import DOT, words

from chb.figlib import FULL, figure, tint

GROUPS = [("moles", "n", 0.010, 0.010, "0.010 mol", "0.010 mol"), ("volume", "V", 0.020, 0.100, "20 mL", "100 mL"),
          ("concentration", "c", 0.50, 0.10, "0.50 mol/L", "0.10 mol/L")]
assert abs(0.020 * 0.50 - 0.010) < 1e-9
assert abs(0.100 * 0.10 - 0.010) < 1e-9


@figure("s15-09-same-moles", size=(FULL, 2.2), kind="graph",
        alt="Three pairs of bars. The moles n are 0.010 mol before and after. The volume V goes from 20 mL to 100 mL. The concentration c goes from 0.50 to 0.10 mol/L.")
def f(c):
    page(c, FULL, 2.2)
    for x, (name, sign, a, b, sa, sb) in zip((2.2, 6.67, 11.14), GROUPS, strict=True):
        for u, v, t, when, fill in ((x - 1.0, a, sa, "before", DOT), (x + 1.0, b, sb, "after", MARK)):
            high = 2.9 * v / max(a, b)
            c.path([(u - 0.6, 1.4), (u + 0.6, 1.4), (u + 0.6, 1.4 + high), (u - 0.6, 1.4 + high)], closed=True, width=0.9, fill=tint(fill, 0.6))
            words(c, u, 1.4 + high + 0.25, t)
            words(c, u, 1.08, when, color="mutedtext")
        c.segment((x - 1.9, 1.4), (x + 1.9, 1.4), width=1.0)
        words(c, x, 0.5, f"{name} ${sign}$")
