"""F4, Chapter 8, fig:chn-enes. The first alkenes, with the number of the double bond."""

from _f4_chain import CHAIN, MINUS, WHERE, page, skeleton

from chb.figlib import FULL, figure, molecules

FOUR = ((molecules.structure("structures/ethene.yaml"), (1, 2), "ethene"), (molecules.structure("structures/propene.yaml"), (3, 2, 1), "propene"),
        (molecules.structure("structures/but-1-ene.yaml"), (1, 2, 3, 4), "but-1-ene"),
        (molecules.structure("structures/2e-but-2-ene.yaml"), (1, 2, 3, 4), "but-2-ene"))
BONDS = []
for mol, chain, name in FOUR:
    double, = (b for b in mol.bonds if b.order == 2)
    BONDS.append(sorted((chain.index(double.a + 1) + 1, chain.index(double.b + 1) + 1)))
    assert mol.formula == f"C{len(chain)}H{2 * len(chain)}"
assert BONDS == [[1, 2], [1, 2], [1, 2], [2, 3]]


@figure("f4-08-ethene-to-hexene", size=(FULL, 1.55), aspect="auto", kind="structure",
        alt="Four skeletons with numbered carbons. Ethene has two carbons and propene three, and their double bond can only start at "
            "carbon 1. But-1-ene and but-2-ene have four carbons, and the double bond starts at carbon 1 or at carbon 2.")
def ethene_to_hexene(c):
    page(c, FULL, 1.55)
    for (mol, chain, name), x, (a, _) in zip(FOUR, (1.35, 4.1, 7.6, 11.4), BONDS, strict=True):
        d = skeleton(c, mol, (x, 2.35), bond=0.95)
        mid = sum(d.atom(n)[1] for n in chain) / len(chain)
        for k, n in enumerate(chain, 1):
            p = d.atom(n)
            low = p[1] < mid if len(chain) > 2 else k == 1
            c.text((p[0], p[1] + (-0.34 if low else 0.34)), rf"\textbf{{{k}}}", color=MINUS if k == a else WHERE)
        c.text((x, 0.75), rf"\strut {name}", color=CHAIN)
        c.text((x, 0.28), rf"\strut $\mathrm{{C_{len(chain)}H_{2 * len(chain)}}}$", color="mutedtext")
