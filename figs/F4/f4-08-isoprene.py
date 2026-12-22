"""F4, Chapter 8, fig:chn-isoprene. 2-Methylbuta-1,3-diene, and a piece of the chain of natural rubber with four of its units."""

from _f4_chain import CHAIN, SIDE, WHERE, page, tint
from _f4_skel import bonds, ray

from chb.figlib import FULL, figure, molecules

ISO = molecules.structure("structures/2-methylbuta-1-3-diene.yaml")
assert ISO.formula == "C5H8" and ISO.smiles == "CC(=C)C=C"
CHAIN4 = [3, 2, 4, 5]                 # carbon 1 to 4 of the name in the record
B = 0.8


def piece(p, units):
    """Units of rubber: single bond up, double bond level, single bond down, and a level single bond to the next unit. Both chain
    ends of a double bond lie below it, on the same side."""
    at, pairs, methyl = {0: p}, [], []
    n = 0
    for u in range(units):
        for deg, order in ((60, 1), (0, 2), (-60, 1), (0, 1)):
            if u == units - 1 and deg == 0 and order == 1:
                continue
            at[n + 1] = ray(at[n], deg, B)
            pairs.append((n, n + 1) if order == 1 else (n, n + 1, 2, -1))
            n += 1
            if deg == 60:
                at[f"m{u}"] = ray(at[n], 120, B)
                pairs.append((n, f"m{u}"))
                methyl.append(f"m{u}")
    return at, pairs, methyl


@figure("f4-08-isoprene", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Above, the skeleton of 2-methylbuta-1,3-diene with the chain numbered 1 to 4, double bonds at 1 and 3 and a methyl group at 2. "
            "Below, a piece of the rubber chain with four units, each with one double bond and one methyl group. Every second unit lies on a tinted field.")
def isoprene(c):
    page(c, FULL, 2.55)
    d = molecules.skeletal(c, ISO, (4.0, 4.6), 0.95)
    mean = sum(d.atom(n)[1] for n in CHAIN4) / 4
    for k, n in enumerate(CHAIN4, 1):
        p = d.atom(n)
        c.text((p[0], p[1] + (0.33 if p[1] > mean else -0.33)), rf"\textbf{{{k}}}", color=WHERE)
    c.circle(d.atom(1), 0.12, n=30, fill=SIDE, color="white", width=0.8)
    c.text((7.6, 5.1), r"\strut 2-methylbuta-1,3-diene", pos="right", gap=0, color=CHAIN)
    c.text((7.6, 4.6), r"\strut isoprene, $\mathrm{C_5H_8}$", pos="right", gap=0, color="mutedtext")
    x0, y0 = 1.0, 1.0
    at, pairs, methyl = piece((x0, y0), 4)
    assert len(at) == 4 * 5
    for u in range(4):
        x = x0 + 3 * B * u
        if u % 2 == 0:
            c.rounded_rect(x - 0.3, y0 - 0.3, x + 2 * B + 0.3, y0 + 1.75, 0.1, width=0, fill=tint(CHAIN, 0.88), color=None)
    bonds(c, at, pairs)
    for name in methyl:
        c.circle(at[name], 0.12, n=30, fill=SIDE, color="white", width=0.8)
    end = max(p[0] for p in at.values())
    for p, s in (((x0, y0), -1), ((end, y0), 1)):
        c.segment((p[0] + s * 0.08, p[1]), (p[0] + s * 0.62, p[1]), color="mutedtext", width=1.2, dash="dotted")
    c.text((end + 0.8, 1.7), r"\strut rubber", pos="right", gap=0, color=CHAIN)
    c.text((end + 0.8, 1.2), r"\strut four units", pos="right", gap=0, color="mutedtext")
