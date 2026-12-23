"""O1, Chapter 3, fig:whe-two-anions. The ions ethanoate and trichloroethanoate as charge maps, with the charges of data/O1/charges-o1.

The whole skin of an ion with a minus charge is beyond the last step of the maps of molecules, so the two ions have the steps IONS."""

from _o1 import RICH
from _o1_03 import molecules, page, words
from _o1_charge import IONS, chargemap, charges, places

from chb.figlib import FULL, figure, tint

H = 2.35
TWO = [("ethanoate", "ethanoate", molecules.structure("structures/ethanoate.yaml"), 0, 0),
       ("trichloroethanoate", "trichloroethanoate", molecules.structure("structures/trichloroethanoate.yaml"), 0, 0)]

oxygens = {}
for _, key, mol, _, _ in TWO:
    q = charges(key)
    oxygens[key] = sum(q[i + 1] for i, a in enumerate(mol.with_hydrogens().atoms) if a.symbol == "O")
    assert abs(sum(q.values()) + 1) < 0.0011
assert oxygens["trichloroethanoate"] > oxygens["ethanoate"] + 0.05        # less minus at the oxygen atoms, as the caption says


@figure("o1-03-trichloroethanoate-map", size=(FULL, H), kind="structure",
        alt="Charge maps of two ions in one scale of reds. Ethanoate is dark red round its two oxygen atoms and paler at the methyl group. Trichloroethanoate is paler "
            "round its two oxygen atoms, and a pale red goes on over the chlorine atoms.")
def two(c):
    page(c, FULL, H)
    for k, (name, key, mol, turn, tilt) in enumerate(TWO):
        x, y = 3.4 + 6.4 * k, 3.6
        chargemap(c, mol, charges(key), at=(x, y), turn=turn, tilt=tilt, scale=0.62, xyz=places(key), steps=IONS)
        words(c, x, y - 2.3, name, "mutedtext")
    n = len(IONS) + 1
    for k in range(n):
        x = 4.6 + 4.0 * k / n
        c.polygon([(x, 0.3), (x + 4.0 / n, 0.3), (x + 4.0 / n, 0.58), (x, 0.58)], fill="#F6F6F4" if k == 0 else tint(RICH, 0.86 - 0.15 * (k - 1)), color=None)
    c.polygon([(4.6, 0.3), (8.6, 0.3), (8.6, 0.58), (4.6, 0.58)], color="muted", width=0.6)
    c.text((4.6, 0.44), r"\strut less rich", pos="left", color="mutedtext", gap=3)
    c.text((8.6, 0.44), r"\strut richer", pos="right", color=RICH, gap=3)
