"""F4, Chapter 10, fig:rin-kitchen. Vanillin, thymol, eugenol and cinnamaldehyde with their numbers."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import (
    COUNT,
    MARK,
    MINUS,
    bonded,
    carried,
    locants,
    molecule,
    page,
    skeleton,
    turned,
    upright,
)

VANILLIN = molecules.structure("structures/vanillin.yaml")
THYMOL = molecules.structure("structures/thymol.yaml")
EUGENOL = molecules.structure("structures/eugenol.yaml")
CINNAMON = molecules.structure("structures/cinnamaldehyde.yaml")
ROWS = ((VANILLIN, (5, 4, 3, 10, 9, 8), 6, "vanillin", "vanilla", [1, 3, 4]), (THYMOL, (9, 5, 4, 3, 2, 11), 10, "thymol", "thyme", [1, 2, 5]),
        (EUGENOL, (11, 3, 4, 5, 9, 10), 12, "eugenol", "cloves", [1, 2, 4]))


@figure("f4-10-smell-of-the-kitchen", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Four molecules. Vanillin, from vanilla: a ring with CHO at 1, OCH3 at 3 and OH at 4. Thymol, from thyme: a ring with OH at 1, a "
            "propan-2-yl group at 2 and a methyl group at 5. Eugenol, from cloves: a ring with OH at 1, OCH3 at 2 and a prop-2-enyl group at 4. "
            "Cinnamaldehyde, from cinnamon: a chain of three carbons with the numbers 1, 2 and 3, CHO at 1, and a phenyl group at 3.")
def smell_of_the_kitchen(c):
    page(c, FULL, 2.45)
    xs = (1.75, 5.1, 8.3, 11.9)
    for x, (mol, way, top, name, plant, places) in zip(xs, ROWS, strict=False):
        bonded(mol, way)
        assert carried(mol, way) == places, (name, carried(mol, way))
        d = molecule(c, upright(mol, top, way[0], flip=mol is EUGENOL), (x, 3.6), bond=0.62, around=way)
        locants(c, d, {way[i - 1]: str(i) for i in places}, colour=COUNT, lit={way[0]: MINUS}, inside=0.28)
        c.text((x, 0.95), rf"\strut \textbf{{{name}}}", color=MARK)
        c.text((x, 0.45), rf"\strut {plant}", color="mutedtext")
    d = skeleton(c, turned(CINNAMON, 60), (xs[3], 3.5), bond=0.62)
    locants(c, d, {2: "1", 3: "2", 4: "3"}, colour=COUNT, lit={2: MINUS}, gap=0.24)
    c.text((xs[3], 0.95), r"\strut \textbf{cinnamaldehyde}", color=MARK)
    c.text((xs[3], 0.45), r"\strut cinnamon", color="mutedtext")
