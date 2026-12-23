"""S14, Chapter 1, fig:tie-choose-two. Two tiles and the way that they lead to: NaCl, HCl and Cu. The moving figure
choose-two-elements has seven elements."""

from _s14_01 import MARK, page, panel, sign, tint

from chb.figlib import FULL, figure

METAL, NONMETAL = "#0D9488", "#B45309"


def tile(c, x, y, symbol, kind):
    colour = METAL if kind == "metal" else NONMETAL
    c.rounded_rect(x - 0.5, y - 0.5, x + 0.5, y + 0.5, 0.05, color=colour, width=0.9, fill=tint(colour, 0.82))
    c.label((x, y), rf"\mathrm{{{symbol}}}", pos="center", size="large")
    c.text((x, y - 0.5), kind, pos="below", gap=2, size="footnotesize", color=colour)


@figure("s14-01-choose-two-elements", size=(FULL, 2.4), kind="drawing",
        alt="Three choices of two tiles. Sodium, a metal, with chlorine, a non-metal, gives a row of plus and minus ions in turn. Hydrogen with chlorine, two "
            "non-metals, gives a molecule with a shared pair. Copper with copper gives plus ions in rows with electrons between them.")
def choose(c):
    page(c, FULL, 2.4)
    for k, (a, ka, b, kb, word) in enumerate((("Na", "metal", "Cl", "non-metal", "give"), ("H", "non-metal", "Cl", "non-metal", "share"), ("Cu", "metal", "Cu", "metal", "pool"))):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.05, x + 4.3, 5.95)
        tile(c, x + 1.1, 5.2, a, ka)
        tile(c, x + 3.2, 5.2, b, kb)
        c.text((x + 2.15, 5.2), "+", pos="center")
        c.arrow((x + 2.15, 4.1), (x + 2.15, 3.45), color="muted", width=1.0)
        c.text((x + 2.15, 0.45), rf"\textbf{{{word}}}", pos="center", color=MARK)
        for i in range(4):
            for j in range(2):
                p = (x + 0.95 + 0.8 * i, 1.5 + 0.85 * j)
                if k == 0:
                    sign(c, p, (i + j) % 2 == 0, 0.24 if (i + j) % 2 == 0 else 0.36)
                elif k == 2:
                    c.circle(p, 0.26, color="#B45309", width=0.8, fill="white")
                    c.label(p, "+", pos="center")
        if k == 2:
            for u, v in ((0.55, 1.95), (1.35, 1.1), (1.35, 2.0), (2.15, 1.5), (2.2, 2.75), (2.95, 1.9), (3.35, 1.05), (3.75, 1.95)):
                sign(c, (x + u, v), False, 0.09)
        if k == 1:
            c.label((x + 1.3, 2.0), r"\mathrm{H}", pos="center", size="large")
            c.label((x + 3.0, 2.0), r"\mathrm{Cl}", pos="center", size="large")
            c.circle((x + 2.05, 2.0), 0.55, color=MARK, width=0.8, dash="dashed")
            for s in (-1, 1):
                sign(c, (x + 2.05, 2.0 + 0.2 * s), False, 0.12)
