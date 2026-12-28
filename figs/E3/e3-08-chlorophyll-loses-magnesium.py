"""E3, Chapter 8. Chlorophyll and pheophytin as squares."""

from _e3_08 import BACK, FAT, FILL, FULL, GREEN, GREY, INK, MAGNES, MARK, NITRO, OLIVE, atom, bent, bond, chain, figure, letter, page, swatch, tint, words


@figure("e3-08-chlorophyll-loses-magnesium", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left, a square ring with four nitrogen atoms and a magnesium ion in the middle, with a long tail, on a green "
             "field. Two hydrogen ions come from above and the magnesium ion leaves. Right, the same ring with two hydrogen "
             "atoms at two of the nitrogen atoms, on an olive field.")
def chlorophyll_loses_magnesium(c):
    page(c, FULL, 2.6)
    for x, color, name in ((3.0, GREEN, "chlorophyll"), (10.4, OLIVE, "pheophytin")):
        c.rounded_rect(x - 1.35, 2.55, x + 1.35, 5.25, 0.3, fill=tint(color, 0.35), color=color, width=2.4, layer=BACK)
        four = [(x, 4.85), (x + 0.95, 3.9), (x, 2.95), (x - 0.95, 3.9)]
        if name == "chlorophyll":
            for p in four:
                bond(c, (x, 3.9), p, gap=0.24)
            c.circle((x, 3.9), 0.4, fill=tint(MAGNES, 0.6), color=MAGNES, width=1.2)
            atom(c, x, 3.9, "Mg", INK)
        for k, p in enumerate(four):
            letter(c, p, "N", NITRO, 0.23)
            if name == "pheophytin" and k % 2 == 0:
                q = (x, 4.25 if k == 0 else 3.55)
                bond(c, p, q, gap=0.21)
                atom(c, *q, "H")
        c.segment((x - 1.35, 2.75), (x - 1.75, 2.35), color=FAT, width=2.0)
        chain(c, x - 1.75 - 0.0, 2.2, n=11, step=0.24)
        words(c, x, 1.55, name)
        swatch(c, x, 0.8, color, 2.4, 0.6)
    bent(c, (4.9, 3.9), (8.5, 3.9), 0.0, INK, 1.6)
    atom(c, 5.6, 5.55, "2 H^+", "#B91C1C")
    bent(c, (5.75, 5.25), (6.5, 4.0), 0.25, GREY)
    atom(c, 8.0, 5.55, "Mg^{2+}", MAGNES)
    bent(c, (6.9, 4.0), (7.65, 5.25), 0.25, GREY)
    words(c, 6.7, 3.4, "warm, acid")
