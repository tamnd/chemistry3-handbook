"""F4, Chapter 8, fig:chn-name-machine. The name of 4-ethyl-3-methylheptane in four steps. The moving figure is interactive/name-machine."""

from _f4_chain import CHAIN, SIDE, WHERE, along, best_chain, branch_name, branches, dots, name_of, numbers, page, prefixes, skeleton

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/4-ethyl-3-methylheptane.yaml")
MAIN = best_chain(MOL)
PARTS = [(k, branch_name(MOL, m, MAIN[k - 1])) for k, m in branches(MOL, MAIN)]
assert PARTS == [(3, "methyl"), (4, "ethyl")] and prefixes(PARTS) + "heptane" == name_of(MOL) == "4-ethyl-3-methylheptane"
STEPS = (("chain", "hept"), ("numbers", "3 and 4, not 4 and 5"), ("branches", "ethyl, methyl"), ("write", "4-ethyl-3-methylheptane"))


@figure("f4-08-name-machine", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four frames with the same skeleton. In the first the chain of seven has a band, and the word is hept. In the second the chain "
            "has the numbers 1 to 7, and the branches sit at 3 and 4, not at 4 and 5. In the third the two branches are marked and sorted: ethyl, methyl. "
            "In the fourth the whole name stands under the drawing.")
def name_machine(c):
    page(c, FULL, 3.0)
    mol = along(MOL)
    for k, (head, say) in enumerate(STEPS):
        x, y = 0.35 + 6.6 * (k % 2), 5.75 - 3.75 * (k // 2)
        c.text((x, y + 1.35), rf"\strut \textbf{{{k + 1}}}\quad {head}", pos="right", gap=0, color="mutedtext")
        d = skeleton(c, mol, (x + 3.1, y), bond=0.8, highlight=MAIN if k == 0 else ())
        if k in (1, 3):
            numbers(c, d, MAIN, WHERE)
        if k >= 2:
            dots(c, d, [n for n in range(1, len(mol.atoms) + 1) if n not in MAIN], SIDE, r=0.11)
        c.text((x + 3.1, y - 1.5), rf"\strut {say}", color=(CHAIN, WHERE, SIDE, "ink")[k])
