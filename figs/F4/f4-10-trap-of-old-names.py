"""F4, Chapter 10, fig:rin-traps. Three old names, what each seems to say, and what the molecule has."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import MARK, MINUS, cross, hook, molecule, page

CASES = ((molecules.structure("structures/phenol.yaml"), ("carbolic ", "acid"), "a COOH group", "an OH group on the ring"),
         (molecules.structure("structures/theobromine.yaml"), ("theo", "bromine"), "an atom of bromine", "C, H, N and O"),
         (molecules.structure("structures/nicotinic-acid.yaml"), ("", "nicotin", "ic acid"), "nicotine", "a COOH group at place 3"))
FORMULAS = [m.formula for m, *_ in CASES]
assert FORMULAS == ["C6H6O", "C7H8N4O2", "C6H5NO2"] and not any("Br" in f for f in FORMULAS)


@figure("f4-10-trap-of-old-names", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three names over three molecules. Carbolic acid seems to say a COOH group, and the molecule has an OH group on a ring. Theobromine seems to say "
            "an atom of bromine, and the molecule has carbon, hydrogen, nitrogen and oxygen only. Nicotinic acid seems to say nicotine, and the "
            "molecule has a COOH group at place 3 of a ring with nitrogen.")
def trap_of_old_names(c):
    page(c, FULL, 2.3)
    for k, (mol, name, seems, has) in enumerate(CASES):
        x = 2.25 + 4.48 * k
        if k:
            c.segment((x - 2.24, 0.3), (x - 2.24, 5.6), color="muted", width=0.5)
        parts = [rf"\text{{{p}}}" if i != 1 else rf"\underline{{\text{{\textbf{{{p}}}}}}}" for i, p in enumerate(name)]
        c.label((x, 5.45), "".join(parts), pos="center")
        c.text((x + 0.2, 4.8), rf"\strut {seems}", color=MINUS)
        cross(c, x - 1.75, 4.8, r=0.13)
        molecule(c, mol, (x, 2.75), bond=0.72)
        c.text((x + 0.2, 0.45), rf"\strut {has}", color=MARK)
        hook(c, x - 2.0, 0.5, r=0.14)
