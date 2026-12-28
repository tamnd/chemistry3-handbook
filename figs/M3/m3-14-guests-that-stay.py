"""M3, Chapter 14, fig:las-guests. Two melts with oxygen from above: who goes into the slag and who stays. The order is that of the map of oxides (P3, def:cou-ellingham)."""

from _m3_14 import (
    ALU,
    BACK,
    CERAMIC,
    COPPER,
    FULL,
    GREY,
    IRON,
    RIGHT,
    WRONG,
    ball,
    figure,
    page,
    rect,
    says,
    tint,
    words,
)

SI, MG = "#7C3AED", "#15803D"
INKS = {"Fe": IRON, "Al": ALU, "Cu": COPPER, "Si": SI, "Mg": MG}
STEEL = (["Si", "Al", "Si", "Al", "Fe", "Si"], ["Fe Fe Fe Cu Fe Fe Fe", "Fe Fe Fe Fe Fe Cu", "Fe Cu Fe Fe Fe Fe Fe", "Fe Fe Fe Fe Fe Fe"])
METAL_ = (["Mg", "Al", "Al", "Mg", "Al", "Al"], ["Al Al Fe Al Al Al Al", "Al Al Al Al Cu Al", "Al Fe Al Al Al Al Al", "Al Al Si Al Al Al"])


@figure("m3-14-guests-that-stay", size=(FULL, 3.0), kind="drawing",
        alt="Two pots of melt with oxygen from above. In the melt of steel silicon and aluminium stand in the slag on top, and copper stays between the atoms of iron. In the melt of aluminium the slag holds aluminium itself and a little magnesium, and iron, copper and silicon stay below.")
def guests(c):
    page(c, FULL, 3.0)
    for k, (title, (slag, melt), good, bad) in enumerate((("a melt of steel", STEEL, "silicon and aluminium go", "copper stays"), ("a melt of aluminium", METAL_, "only a few, such as magnesium, go", "iron, copper and silicon stay"))):
        x = 0.25 + 6.7 * k
        words(c, x + 3.1, 7.2, rf"\textbf{{{title}}}")
        for u in (2.3, 3.9):
            c.path([(x + u, 6.9), (x + u, 6.12)], arrow="->", color=WRONG, width=1.8)
        words(c, x + 3.1, 6.55, r"$\mathrm{O_2}$", colour=WRONG)
        rect(c, x + 0.6, 5.0, x + 5.6, 5.95, colour=CERAMIC, fill=tint(CERAMIC, 0.75), layer=BACK, width=0.6)
        rect(c, x + 0.6, 1.95, x + 5.6, 5.0, colour=GREY, fill=tint(GREY, 0.88), layer=BACK, width=0.6)
        c.path([(x + 0.55, 6.1), (x + 0.55, 1.9), (x + 5.65, 1.9), (x + 5.65, 6.1)], color="ink", width=2.4)
        for i, w in enumerate(slag):
            ball(c, x + 1.0 + 0.84 * i, 5.47, 0.29, INKS[w], w, 0.5)
        for j, row in enumerate(melt):
            row = row.split()
            for i, w in enumerate(row):
                host = w == ("Fe" if k == 0 else "Al")
                ball(c, x + (1.0 if len(row) == 7 else 1.35) + 0.7 * i, 4.6 - 0.75 * j, 0.31, INKS[w], w, 0.8 if host else 0.4)
        words(c, x + 3.1, 1.45, good, colour=RIGHT)
        words(c, x + 3.1, 1.0, bad, colour=WRONG)
    words(c, 6.67, 5.47, "slag", colour=CERAMIC)
    says(c, 13.2, 0.35, "model")
