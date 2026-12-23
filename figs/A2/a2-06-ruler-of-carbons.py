"""A2, Chapter 6, fig:cnm-ruler. The zones of the carbon shifts as rules of thumb, with measured lines: 1,4-dimethylbenzene (record 834 of the
BMRB), linalool (1138), glucose (855), phenyl ethanoate (PubChem) and file 2 of the opening."""

from _a2 import CARBON, GREY, page, tint
from _a2_06 import even, lines, tags

from chb.figlib import FULL, figure

H = 2.95
LINES = (192.1, 169.53, 134.70, 128.92, 98.64, 94.83, 73.51, 20.98)
ZONES = ((220, 185, ("aldehydes,", "ketones"), 1), (185, 160, ("esters,", "acids,", "amides"), 1), (160, 100, ("C=C and rings,", "C$\\equiv$N"), 1), (110, 90, ("two O",), 0),
         (90, 50, ("one single", "bond to O"), 1), (50, 0, ("chains: CH$_3$,", "CH$_2$, CH, C"), 1))
_zone = lambda v: [k for k, (a, b, _, _) in enumerate(ZONES) if b <= v <= a]
assert [_zone(v)[0] for v in LINES] == [0, 1, 2, 2, 3, 3, 4, 5]


@figure("a2-06-ruler-of-carbons", size=(FULL, H), aspect="auto", kind="graph",
        alt="A ruler from 220 to 0 ppm with six zones above it: aldehydes and ketones 185 to 220, esters, acids and amides 160 to 185, C=C, rings and C≡N 100 to 160, two oxygen atoms 90 to 110, one single bond to oxygen "
            "50 to 90, chains 0 to 50. Measured lines stand at 192.1, 169.53, 134.70, 128.92, 98.64, 94.83, 73.51 and 20.98.")
def ruler(c):
    page(c, FULL, H)
    s = even(c, (0.4, 13.06, 1.15, 2.25), LINES, 1.0, mark=False)
    tags(s, LINES, 1.0, [f"{v:g}" if v > 190 else f"{v:.2f}" for v in LINES], up=0.6, gap=1.08)
    for left, right, name, row in ZONES:
        y = 4.2 if row else 3.45
        a, b = s.x(left) + 0.03, s.x(right) - 0.03
        c.rounded_rect(a, y, b, y + 0.55, 0.08, color=CARBON if row else GREY, width=1.0, fill=tint(CARBON if row else GREY, 0.8))
        if row:
            c.text(((a + b) / 2, y + 0.27), rf"\strut {right} to {left}")
            lines(c, (a + b) / 2, 5.05 + 0.42 * len(name), name)
        else:
            lines(c, a - 0.1, y + 0.27, [f"{name[0]}, {right} to {left}"], pos="left")
