"""F4, Chapter 10, fig:rin-caffeine. Caffeine with the nine places of purine and the parts of its name."""

from chb.figlib import figure, molecules

from _f4_hetero import CAFFEINE, nine, purine
from _f4_ring import COUNT, MARK, MINUS, molecule, page
from _f4_tags import word

MOL = molecules.structure("structures/caffeine.yaml")
METHYL, OXYGEN = {1: 10, 3: 14, 7: 1}, {2: 12, 6: 8}
assert MOL.formula == "C8H10N4O2"
assert all(m - 1 in MOL._near(CAFFEINE[k - 1] - 1) for k, m in (METHYL | OXYGEN).items())
PARTS = (("1,3,7-", 1.35, COUNT, "where"), ("tri", 0.85, COUNT, "three"), ("methyl", 1.55, COUNT, r"$\mathrm{CH_3}$"),
         ("purine", 1.5, MARK, "nine places"), ("-2,6-", 1.15, MINUS, "where"), ("di", 0.7, MINUS, "two"), ("one", 0.95, MINUS, r"C$=$O"))
NAME = "".join(p[0] for p in PARTS)
assert NAME == "1,3,7-trimethylpurine-2,6-dione"
WIDTH, HEIGHT = 4.24, 2.75


@figure("f4-10-caffeine-numbered", size=(WIDTH, HEIGHT), aspect="auto", kind="structure",
        alt="Caffeine, with the places 1 to 9 of its two rings. Methyl groups are at the nitrogen atoms 1, 3 and 7. Double-bonded oxygen is at "
            "carbon 2 and carbon 6. Below, the name in parts: 1,3,7-trimethyl, purine, and 2,6-dione.")
def caffeine(c):
    page(c, WIDTH, HEIGHT)
    d = molecule(c, purine(MOL, CAFFEINE), (5.1, 4.45), bond=1.12, around=CAFFEINE, letters=tuple(METHYL.values()))
    ink = {n: COUNT if k in METHYL else MINUS if k in OXYGEN else "mutedtext" for k, n in enumerate(CAFFEINE, 1)}
    nine(c, d, CAFFEINE, ink, ink, d=0.4)
    word(c, 1.36, 0.95, PARTS)
