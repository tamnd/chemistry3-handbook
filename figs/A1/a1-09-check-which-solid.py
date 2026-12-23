"""A1, Chapter 9, fig:grv-check-solids. Three solids with magnesium, and what each of them does in heat."""

from _a1_09 import RIM, STRUT, W, box, crucible, lines, page

from chb.figlib import FULL, figure

H = 2.55
MG = 24.305
CARDS = ((r"\mathrm{MgO}", 40.30, 1, ("nothing leaves,", "it stays as it is")), (r"\mathrm{Mg_2P_2O_7}", 222.55, 2, ("nothing leaves,", "it stays as it is")),
         (r"\mathrm{MgNH_4PO_4\cdot 6H_2O}", 245.41, 1, ("water and ammonia", "leave, already early")))
GOT = [10.0 * m / (n * MG) for _, m, n, _ in CARDS]
assert [round(g, 1) for g in GOT] == [16.6, 45.8, 101.0]


@figure("a1-09-check-which-solid", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three cards. Magnesium oxide, 40.30 grams per mole: nothing leaves in heat. Magnesium diphosphate, Mg2P2O7, 222.55 grams per mole: nothing leaves in heat. Magnesium ammonium "
            "phosphate with six waters, 245.41 grams per mole: water and ammonia leave already early. The molar mass of magnesium is 24.31 grams per mole.")
def cards(c):
    page(c, FULL, H)
    s = W / 3
    for i, (formula, m, _, words) in enumerate(CARDS):
        x = (i + 0.5) * s
        box(c, x - s / 2 + 0.12, 0.85, x + s / 2 - 0.12, 6.3)
        c.text((x, 5.85), f"${formula}$")
        c.text((x, 5.3), STRUT + f"{m:.2f} g/mol", color="mutedtext")
        crucible(c, x, 2.75, 1.7, 1.15, 0.5)
        for k in (-1, 0, 1):
            c.path([(x + 0.36 * k + 0.05 * (-1) ** j, 2.05 + 0.13 * j) for j in range(5)], color="#B45309", width=1.3, smooth=True)
        if i == 2:
            for k in (-1, 0, 1):
                c.arrow((x + 0.42 * k, 3.95), (x + 0.6 * k, 4.75), color=RIM, width=1.2)
        lines(c, x, 1.45, words, color="mutedtext")
    c.text((W / 2, 0.35), STRUT + "$M(\\mathrm{Mg}) = 24.31$ g/mol")
