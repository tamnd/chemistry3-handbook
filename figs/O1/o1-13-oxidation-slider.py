"""O1, Chapter 13, fig:oxy-slider. Four alcohols and the electrons that each can give, the still picture of interactive/oxidation-slider."""

from _o1_13 import WRONG, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.75
ROWS = ((r"$\mathrm{CH_3OH}$", ("methanol", "methanal", "methanoic acid", "carbon dioxide"), -2),
        (r"$\mathrm{CH_3CH_2OH}$", ("ethanol", "ethanal", "ethanoic acid"), -1),
        (r"$\mathrm{(CH_3)_2CHOH}$", ("propan-2-ol", "propanone"), 0),
        (r"$\mathrm{(CH_3)_3COH}$", ("2-methylpropan-2-ol",), 1))
HYDROGENS = (3, 2, 1, 0)                 # on the carbon atom with the OH: one step for each
assert all(len(names) == h + 1 for (_, names, _), h in zip(ROWS, HYDROGENS))
assert all(n0 + 2 * (len(names) - 1) == 4 - carbons for (_, names, n0), carbons in zip(ROWS, (0, 1, 2, 3)))


@figure("o1-13-oxidation-slider", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A chart with four rows over the number of electrons that a molecule has given: 0, 2, 4 and 6. Methanol goes over methanal and methanoic acid to carbon dioxide. Ethanol goes "
            "over ethanal to ethanoic acid. Propan-2-ol goes to propanone. 2-Methylpropan-2-ol stays at 0. In each box is the oxidation number of the carbon atom.")
def oxidation_slider(c):
    page(c, FULL, H)
    x = [2.0 + 3.18 * k for k in range(4)]
    for k in range(4):
        words(c, x[k], 0.95, f"{2 * k}")
    words(c, 6.8, 0.35, "electrons that have gone to the oxidant")
    c.path([(0.4, 1.3), (13.2, 1.3)], color="ink", width=0.9, arrow="->")
    for j, (_, names, start) in enumerate(ROWS):
        y = 6.2 - 1.32 * j
        for k, name in enumerate(names):
            wide = 1.24 if j < 3 else 1.6
            c.rounded_rect(x[k] - wide, y - 0.5, x[k] + wide, y + 0.5, 0.1, fill=tint("accent", 0.9 - 0.12 * k), color=None, layer=FILL)
            words(c, x[k], y + 0.19, name)
            c.text((x[k], y - 0.24), f"${start + 2 * k:+d}$" if start + 2 * k else "$0$", color="mutedtext")
            if k:
                c.path([(x[k - 1] + 1.3, y), (x[k] - 1.3, y)], color="accent", width=1.1, arrow="->")
        end = x[len(names) - 1] + (1.36 if j < 3 else 1.75)
        c.segment((end, y - 0.4), (end, y + 0.4), color=WRONG, width=2.0)
