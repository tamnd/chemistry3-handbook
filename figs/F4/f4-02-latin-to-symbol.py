"""F4, Chapter 2, fig:sym-latin. Eight Latin names of metals: the letters that stay as the symbol, and those that go."""

from _f4_signs import MARK, NAME, STRUT, page, tint

from chb.figlib import FULL, figure

NAMES = (("natrium", "Na", "sodium"), ("kalium", "K", "potassium"), ("ferrum", "Fe", "iron"), ("cuprum", "Cu", "copper"),
         ("argentum", "Ag", "silver"), ("aurum", "Au", "gold"), ("plumbum", "Pb", "lead"), ("hydrargyrum", "Hg", "mercury"))
CELL = 0.38


def kept(name, symbol):
    """The places of the letters of the symbol in the name: the first one, and then the first place of the second one."""
    out = [0]
    assert name[0].upper() == symbol[0]
    if len(symbol) == 2:
        out.append(name.index(symbol[1], 1))
    return out


@figure("f4-02-latin-to-symbol", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Eight Latin names, letter by letter, with the letters of the symbol in colour: natrium Na, kalium K, ferrum Fe, cuprum "
            "Cu, argentum Ag, aurum Au, plumbum Pb, hydrargyrum Hg. The English names are sodium, potassium, iron, copper, silver, "
            "gold, lead and mercury.")
def latin_to_symbol(c):
    page(c, FULL, 1.9)
    for k, (name, symbol, english) in enumerate(NAMES):
        assert NAME[symbol] == english
        x0, y = 0.1 + 6.75 * (k // 4), 3.85 - 1.18 * (k % 4)
        stay, side = kept(name, symbol), (3.35, 4.7)[k // 4]
        for i, letter in enumerate(name):
            x = x0 + CELL * i
            c.rounded_rect(x, y, x + CELL - 0.03, y + 0.56, 0.05, fill=tint(MARK, 0.78) if i in stay else "white",
                           color=MARK if i in stay else "light", width=0.9 if i in stay else 0.6)
            c.text((x + CELL / 2 - 0.015, y + 0.28), STRUT + letter, color=MARK if i in stay else "mutedtext")
        c.label((x0 + side, y + 0.28), rf"\mathrm{{{symbol}}}", pos="center", color=MARK, size="large")
        c.text((x0 + side + 0.4, y + 0.28), STRUT + english, pos="right")
