"""P1, Chapter 7, fig:per-cards-on-a-floor. The cards of the lab in their places, with the three gaps. The cards have the
numbers of the table in the lab, and the oxides are those that Mendeleev gives in The Principles of Chemistry (1897), pages 13 and 36."""

from _p1_07 import tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

OXIDES = {"E_2O": ("#1D4ED8", "H Li Na K Cu"), "EO": ("#0D9488", "Be Mg Ca Zn"), "E_2O_3": ("#B45309", "B Al Fe"),
          "EO_2": ("#86198F", "C Si Ti"), "E_2O_5": ("#4D7C0F", "N P V As"), "EO_3": ("#EAB308", "S Cr"), "E_2O_7": ("#BE123C", "Cl Mn")}
CARDS = ("He H Ne F O N Ar Kr Cl Br P K Na S Li Se Zn Mg Al As Ca Cu Mn Be Si Ni Co Fe Ti Cr V B C").split()   # the cards 1 to 33 in the table of the lab


def place(z):
    """The column and the row of element z, up to krypton."""
    if z <= 2:
        return (1, 1) if z == 1 else (18, 1)
    if z <= 18:
        k = (z - 3) % 8
        return k + 1 if k < 2 else k + 11, 2 + (z - 3) // 8
    return z - 18, 4


@figure("p1-07-cards-on-a-floor", size=(FULL, 2.35), kind="drawing",
        alt="Four rows of cards laid out as the periodic table from hydrogen to krypton. Each card has the symbol, its number in the list of the lab and a colour for its "
            "oxide. In the first three rows equal colours stand below each other, and the fourth row has the series of colours twice. Three places with a dashed edge and a question mark are empty: after calcium, and two after zinc.")
def cards(c):
    kind = {s: k for k, (_, names) in OXIDES.items() for s in names.split()}
    assert len(set(CARDS)) == 33 and len(kind) == 23
    for z in range(1, 37):
        s = el.SYMBOLS[z - 1]
        x, y = place(z)
        y = -1.3 * y
        gap = s not in CARDS
        colour = "white" if gap else tint(OXIDES[kind[s]][0], 0.72) if s in kind else "#F1F1EE"
        c.polygon([(x - 0.46, y - 0.58), (x + 0.46, y - 0.58), (x + 0.46, y + 0.58), (x - 0.46, y + 0.58)], fill=colour, width=1.0 if gap else 0.6,
                  color="muted" if gap else "ink", dash="dashed" if gap else None)
        if gap:
            c.text((x, y), "?", pos="center", size="large")
        else:
            c.label((x, y + 0.22), rf"\vphantom{{\mathrm{{Mg}}}}\mathrm{{{s}}}", pos="center")
            c.text((x, y - 0.27), str(CARDS.index(s) + 1), pos="center", size="small")
    for i, (k, (colour, _)) in enumerate([*OXIDES.items(), ("none", ("", ""))]):
        x, y = 3.4 + 2.25 * (i % 4), -1.0 - 1.0 * (i // 4)
        c.polygon([(x - 0.2, y - 0.25), (x + 0.2, y - 0.25), (x + 0.2, y + 0.25), (x - 0.2, y + 0.25)], fill=tint(colour, 0.72) if colour else "#F1F1EE", width=0.6)
        c.text((x + 0.3, y), "none", pos="right") if k == "none" else c.label((x + 0.3, y), rf"\mathrm{{{k}}}", pos="right")
    c.view(0.4, 18.6, -5.9, -0.6)
