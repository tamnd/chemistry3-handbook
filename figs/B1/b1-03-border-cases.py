"""B1, Chapter 3, fig:ami-border. Histidine, tyrosine, cysteine and tryptophan, each with its two faces."""

from _b1 import GROUPS, STRUT, badge, page
from _b1_03 import amino, write
from _b1_numbers import CHAIN, PH_CELL, with_proton

from chb.figlib import FULL, figure

FACES = {
    "His": ("histidine", ("polar", "82 % neutral"), ("plus", "18 % positive")),
    "Tyr": ("tyrosine", ("oily", "the flat ring"), ("polar", "the OH at its end")),
    "Cys": ("cysteine", ("oily", "the S, in oil"), ("polar", "the SH, near an O")),
    "Trp": ("tryptophan", ("oily", "the double ring"), ("polar", "the NH at its edge")),
}


@figure("b1-03-border-cases", size=(FULL, 2.55), kind="structure",
        alt="The side chains of histidine, tyrosine, cysteine and tryptophan. Under each one two lines say which faces it has. Histidine: 82 percent "
            "neutral and polar, 18 percent positive at pH 7.2. Tyrosine: the flat ring is oily, the OH is polar. Cysteine: the S among oily "
            "parts, the SH near an O. Tryptophan: the double ring is oily, the NH at its edge is polar.")
def draw(c):
    page(c, FULL, 2.55)
    assert round(100 * with_proton(PH_CELL, CHAIN["His"])) == 18
    for k, (n, (word, *faces)) in enumerate(FACES.items()):
        x, y = 0.3 + 3.32 * k, 2.6
        mid = x + 1.0 + {"His": 0.0, "Tyr": -0.2, "Cys": 0.1, "Trp": -0.35}[n]
        places = amino(c, n, mid, y, b=0.62, common=False, colour=GROUPS[faces[0][0]], width=1.3)
        for q in places:
            if n != "His" and q[2] in ("OH", "SH", "NH"):
                spot = q[:2]
                c.circle(spot, 0.15, n=30, fill="white", color=None)
                write(c, spot, q[2], False, GROUPS["polar"])
            elif n == "His" and q[2] == "N":
                badge(c, "plus", q[0] + 0.36, q[1] - 0.26, 0.15)
        c.text((x + 1.3, y - 0.42), STRUT + word)
        for j, (kind, say) in enumerate(faces):
            badge(c, kind, x + 0.12, 1.45 - 0.55 * j, 0.17)
            c.text((x + 0.3, 1.45 - 0.55 * j), STRUT + say.replace("%", r"\%"), pos="right", color="mutedtext", gap=2)
    c.text((0.35, 0.35), STRUT + "Histidine at pH 7.2, in a chain.", pos="right", color="mutedtext", gap=0)
