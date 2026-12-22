"""F4, Chapter 8, fig:chn-opening. A petrol pump that says "octane", and the molecule that the scale is made with."""

import numpy as np
from _f4_chain import CHAIN, along, best_chain, dots, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules, tint

MOL = molecules.structure("structures/2-2-4-trimethylpentane.yaml")
assert name_of(MOL) == MOL.name and MOL.formula == "C8H18"


@figure("f4-08-opening-pump", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="On the left a petrol pump with a hose and a sign that says octane 95. On the right the skeleton of the molecule of the "
            "octane scale, 2,2,4-trimethylpentane. Its longest chain has five carbons, numbered 1 to 5, and three more carbons hang on it.")
def opening_pump(c):
    page(c, FULL, 2.5)
    body = tint("#0F6868", 0.86)
    c.rounded_rect(1.4, 0.55, 4.0, 5.9, 0.18, width=1.2, fill=body, color="ink")
    c.rounded_rect(1.1, 0.3, 4.3, 0.55, 0.05, width=1.0, fill="light", color="ink")
    c.rounded_rect(1.7, 4.55, 3.7, 5.55, 0.08, width=0.9, fill="white", color="ink")
    c.text((2.7, 5.05), "32.50 L", color="ink")
    c.rounded_rect(1.7, 2.6, 3.7, 4.2, 0.08, width=0.9, fill="white", color="ink")
    c.text((2.7, 3.8), "OCTANE", color="ink")
    c.text((2.7, 3.1), r"\Large\textbf{95}", color="#B45309")
    hose = [(4.0 + 1.15 * np.sin(t) ** 0.8, 3.15 + 1.95 * np.cos(t)) for t in np.linspace(0, np.pi * 0.86, 60)]
    c.path([*hose, (4.42, 1.5), (4.4, 2.0), (4.42, 2.75)], width=2.2, color="#334155")
    c.path([(4.0, 3.2), (4.5, 3.2), (4.72, 3.62)], width=3.4, color="#334155")
    c.path([(4.42, 2.75), (4.5, 3.2)], width=2.4, color="#334155")
    mol = along(MOL)
    d = skeleton(c, mol, (9.6, 3.6), bond=1.15)
    chain = best_chain(mol)
    dots(c, d, chain, CHAIN, r=0.17)
    for k, a in enumerate(chain, 1):
        c.text(d.atom(a), rf"\footnotesize\textbf{{{k}}}", color="white")
    dots(c, d, [n for n in range(1, 9) if n not in chain], "#64748B", r=0.1)
    c.text((9.6, 1.75), r"\strut five carbons in a chain, and three more", color="ink")
    c.text((9.6, 1.2), r"\strut formula $\mathrm{C_8H_{18}}$", color="mutedtext")
