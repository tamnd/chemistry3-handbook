"""F4, Chapter 10, fig:rin-purine. The nine places of purine and the way of the count."""

import numpy as np
from chb.figlib import figure, molecules

from _f4_hetero import PURINE, purine
from _f4_ring import COUNT, MARK, molecule, page

MOL = molecules.structure("structures/purine.yaml")
WIDTH, HEIGHT = 3.9, 2.35


@figure("f4-10-purine-numbers", size=(WIDTH, HEIGHT), aspect="auto", kind="structure",
        alt="Purine. The numbers 1 to 6 go round the ring of six against the clock, from the nitrogen at the upper left. "
            "Then 7, 8 and 9 go round the ring of five with the clock, from the nitrogen at the top. Nitrogen is at 1, 3, 7 and 9.")
def purine_numbers(c):
    page(c, WIDTH, HEIGHT)
    d = molecule(c, purine(MOL, PURINE), (5.0, 2.95), bond=1.35, around=PURINE)
    at = [np.asarray(d.atom(n), float) for n in PURINE]
    six, five = np.mean(at[:6], axis=0), np.mean([at[k] for k in (3, 4, 6, 7, 8)], axis=0)
    for path, mid, ink in ((range(6), six, COUNT), ((6, 7, 8), five, MARK)):
        pts = [at[k] + 0.62 * (mid - at[k]) / np.hypot(*(mid - at[k])) for k in path]
        c.path([tuple(p) for p in pts], color=ink, width=1.0, arrow="->", dash="dashed", opacity=0.6)
        for k in path:
            p = at[k] + 0.62 * (mid - at[k]) / np.hypot(*(mid - at[k]))
            c.circle(tuple(p), 0.19, n=30, fill="white", color=ink, width=0.9)
            c.label(tuple(p), rf"\mathbf{{{k + 1}}}", pos="center", size="scriptsize", color=ink)
    c.text((2.3, 0.45), r"\strut first 1 to 6", color=COUNT)
    c.text((7.4, 0.45), r"\strut then 7 to 9", color=MARK)
