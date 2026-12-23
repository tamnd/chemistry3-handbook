"""A2, Chapter 11, fig:noe-who-sees. Three bonds from a hydrogen atom to the carbon atom A with the OH, in thymol and in carvacrol."""

from _a2_11 import CARBON, FULL, HMBC, figure, frames, hydrogens, molecules, page, parts, ring, way, words


@figure("a2-11-who-sees-the-oh", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Thymol and carvacrol, each with a filled circle A on the carbon atom that carries the OH. In thymol three bonds in "
            "colour with the numbers 1, 2 and 3 go from the hydrogen atom on the CH of the propan-2-yl group to A. In carvacrol they go "
            "from a hydrogen atom of the CH3 group on the ring to A.")
def who(c):
    page(c, FULL, 2.5)
    (a, _, _), (b, _, _) = frames(c, ("thymol", "carvacrol"), 5.55)
    for name, x, atom, group in (("thymol", a, "CH", "the CH group sees A"), ("carvacrol", b, "CH3", r"the CH$_3$ group sees A")):
        part = parts(molecules.structure(f"structures/{name}.yaml"))
        i = part[atom] if atom == "CH" else part[atom][0]
        d = ring(c, name, x - 0.35, 2.95, 0.95, h=[i + 1])
        first = d.part["ring"][0]
        far = max(hydrogens(d, i), key=lambda j: d.at[j][1])
        way(c, d, far, first, HMBC, away=0.3)
        c.circle(d.at[first], 0.23, n=40, color=CARBON, fill=CARBON)
        words(c, *d.at[first], "A", colour="white")
        words(c, x, 0.42, group)
