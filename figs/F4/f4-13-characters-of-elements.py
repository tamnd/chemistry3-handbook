"""F4, Chapter 13, fig:wor-characters. Characters of elements, and the part that says metal, gas, liquid or solid."""

from _f4_world import CJK, COUNT, MARK, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

ROWS = (("metal", "钅", (("钠", "Na"), ("钾", "K"), ("铁", "Fe")), "#475569"), ("gas", "气", (("氧", "O"), ("氢", "H"), ("氯", "Cl")), PLUS),
        ("liquid, not a metal", "氵", (("溴", "Br"),), MARK), ("solid, not a metal", "石", (("碘", "I"), ("硅", "Si"), ("碳", "C")), COUNT))


@figure("f4-13-characters-of-elements", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Four boxes. Metal: a sign, and in it the characters of sodium, potassium and iron. Gas: a sign, and the characters of "
            "oxygen, hydrogen and chlorine. Liquid that is not a metal: a sign, and the character of bromine. Solid that is not a "
            "metal: a sign, and the characters of iodine, silicon and carbon.")
def characters_of_elements(c):
    page(c, FULL, 2.0)
    for i, (what, part, signs, colour) in enumerate(ROWS):
        x, y = 0.05 + 6.75 * (i % 2), 2.62 - 2.5 * (i // 2)
        c.rounded_rect(x, y, x + 6.6, y + 2.35, 0.12, width=0.8, fill="white", color=colour)
        c.rounded_rect(x, y, x + 1.75, y + 2.35, 0.12, width=0.8, fill=tint(colour, 0.86), color=colour)
        c.text((x + 0.875, y + 1.3), CJK % part, size="Huge", color=colour)
        c.text((x + 4.2, y + 2.05), STRUT + what, color=colour)
        for k, (sign, symbol) in enumerate(signs):
            u = x + 2.6 + 1.6 * k
            c.text((u, y + 1.2), CJK % sign, size="Huge")
            c.text((u, y + 0.35), STRUT + symbol, color="mutedtext")
