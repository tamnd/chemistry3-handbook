"""F6, Chapter 8, fig:smo-replace. The ten ways to fill two places with four pieces, and the family of each.
The interactive twin is interactive/replace-a-letter."""

from _f6_08 import FULL, GREY, INK, SOURCE, canvas, card, ch, figure, itertools, say, tint, tower

PIECES = ("H", "CH3", "C2H5", "C2H3O")
ALKYL = ("CH3", "C2H5")


def family(a, b):
    if a == b == "H":
        return "water"
    acid = "C2H3O" in (a, b)
    if a == b == "C2H3O":
        return "acid anhydride"
    if "H" in (a, b):
        return "acid" if acid else "alcohol"
    return "ester" if acid else "ether"


PAIRS = list(itertools.combinations_with_replacement(PIECES, 2))
assert len(PAIRS) == 10
assert len({family(*p) for p in PAIRS}) == 6


@figure("f6-08-replace-a-letter", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table with the pieces H, CH3, C2H5 and C2H3O for the upper place at the top and the same pieces for the lower place at the left. Ten fields are filled. "
            "Water is H and H. There are two alcohols, one acid, three ethers, two esters and one acid anhydride.")
def table(c):
    canvas(c, FULL, 3.1)
    x0, y0, w, h = 1.35, 6.9, 3.0, 1.72
    for j, b in enumerate(PIECES):
        say(c, x0 + (j + 0.5) * w, 7.45, ch(b), color=SOURCE if b != "H" else INK)
        say(c, 0.62, y0 - (j + 0.5) * h, ch(b), color=SOURCE if b != "H" else INK)
    for i, a in enumerate(PIECES):
        for j, b in enumerate(PIECES):
            x, y = x0 + j * w, y0 - i * h
            if j < i:
                c.rounded_rect(x + 0.06, y - h + 0.06, x + w - 0.06, y - 0.06, 0.08, color="#D8DDE3", width=0.6, fill=tint(GREY, 0.97))
                continue
            card(c, x + 0.06, y - h + 0.06, x + w - 0.06, y - 0.06, SOURCE, 0.95, 0.9, 0.08)
            tower(c, x + 0.5 * w + 0.25, y - 0.63, ch(a), ch(b), [INK if p == "H" else SOURCE for p in (a, b)], size="footnotesize", d=0.23)
            say(c, x + 0.5 * w, y - h + 0.3, family(a, b))
    say(c, x0 + 0.5 * w, y0 - 3.38 * h, ["Each pair", "stands once."], color=GREY)
