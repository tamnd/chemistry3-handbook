"""F4, Chapter 2, fig:sym-pairs. Four pairs that differ only in the size of one letter."""

from _f4_signs import MARK, MINUS, NAME, PLUS, STRUT, page, tag

from chb.figlib import FULL, figure

PAIRS = (("Co", "cobalt", "CO", "carbon and oxygen"), ("No", "nobelium", "NO", "nitrogen and oxygen"), ("Hf", "hafnium", "HF", "hydrogen and fluorine"),
         ("Si", "silicon", "SI", "the system of units"))
assert all(NAME[s] == name for s, name, _, _ in PAIRS)


@figure("f4-02-case-pairs", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Four pairs of letters. Co is cobalt, and CO is carbon and oxygen. No is nobelium, and NO is nitrogen and oxygen. Hf is "
            "hafnium, and HF is hydrogen and fluorine. Si is silicon, and SI is the international system of units and no substance.")
def case_pairs(c):
    page(c, FULL, 1.6)
    for k, (one, name, two, parts) in enumerate(PAIRS):
        x = 0.1 + 3.36 * k
        tag(c, x + 0.2, 2.75, one, 1.2, MARK)
        c.text((x + 0.2, 2.35), STRUT + name, pos="right", gap=0, color=MARK)
        if two == "SI":
            tag(c, x + 0.2, 1.05, two, 1.2)
        else:
            tag(c, x + 0.2, 1.05, two[0], 0.6, PLUS)
            tag(c, x + 0.8, 1.05, two[1], 0.6, MINUS)
        first, _, last = parts.rpartition(" and ") if " and " in parts else ("the system", "", "of units")
        c.text((x + 0.2, 0.68), STRUT + (first + " and" if " and " in parts else first), pos="right", gap=0, color="mutedtext")
        c.text((x + 0.2, 0.24), STRUT + last, pos="right", gap=0, color="mutedtext")
