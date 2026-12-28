"""T6, Chapter 11, section 5. A wet place works, a dry place does nothing, or it gets hot."""

# names
import math

from _t6 import FILL, MADE, mol, page, says, tint, words
from _t6_09 import CLAY
from _t6_11 import LIQUID, grain

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-11-wet-and-dry", size=(FULL, H), kind="particles",
        alt="Three grains side by side. A wet grain: A comes with the liquid and B leaves with it, and the liquid carries the heat away. A dry grain when A is only in the liquid: nothing comes, nothing happens. A dry grain when A can also come as a vapour: A reacts, and no liquid carries the heat away, so the grain gets hot.")
def way(c):
    page(c, FULL, H)
    xs, y, r = (2.3, 6.75, 11.2), 4.0, 0.85
    c.circle((xs[0], y), r + 0.32, fill=tint(LIQUID, 0.6), color=LIQUID, width=1.0, layer=FILL)
    c.path([(xs[0], 6.7), (xs[0], y + r + 0.32)], color=LIQUID, width=5, layer=FILL)
    c.path([(xs[0], y - r - 0.32), (xs[0], 1.9)], color=LIQUID, width=5, layer=FILL)
    for k, x in enumerate(xs):
        grain(c, x, y, r, colour=MADE if k == 2 else CLAY, share=0.45)
    for x, yy, k in ((xs[0] + 0.0, 5.9, "A"), (xs[0] - 0.95, 4.55, "A"), (xs[0] + 0.98, 4.5, "A"), (xs[0] - 0.9, 3.35, "B"), (xs[0] + 0.88, 3.35, "B"), (xs[0], 2.35, "B")):
        mol(c, x, yy, k, 0.1)
    for a in (0.6, 1.5, 2.4, 3.6, 4.6, 5.7):
        q = xs[2] + 1.35 * math.cos(a), y + 1.35 * math.sin(a)
        mol(c, *q, "A" if a < 4 else "B", 0.1)
    for a in (0.15, 1.05, 2.0, 2.95, 4.15, 5.2):
        c.arrow((xs[2] + 0.95 * math.cos(a), y + 0.95 * math.sin(a)), (xs[2] + 1.5 * math.cos(a), y + 1.5 * math.sin(a)), color=MADE, width=1.2)
    for x, t in zip(xs, (["Wet: it works, and", "the liquid takes the heat."], ["Dry, A only in the", "liquid: it does nothing."], ["Dry, A comes as vapour:", "it works and gets hot."])):
        words(c, x, 1.25, t)
    says(c, 13.35, 0.35, "drawn, not to scale")
