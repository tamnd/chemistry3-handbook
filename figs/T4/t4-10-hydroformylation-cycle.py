"""T4, Chapter 10, fig:ole-hydroformylation-cycle. Five stations round one rhodium atom, for the straight product."""

from _t4_10 import FULL, GOOD, GREY, METAL, NEW, arrow, figure, math, page, tint, words

H = 3.6
X, Y, RX, RY = 6.73, 4.45, 4.35, 3.3
P = r"\mathrm{CH_2{-}CH_2{-}CH_3}"
STATIONS = [("$\\mathrm{H{-}Rh}$", None), (r"$\mathrm{H{-}Rh}$", r"$\mathrm{CH_2{=}CH{-}CH_3}$"), (rf"$\mathrm{{Rh}}{{-}}{P}$", None), (rf"$\mathrm{{Rh{{-}}C(O)}}{{-}}{P}$", None),
            (rf"$\mathrm{{H_2Rh{{-}}C(O)}}{{-}}{P}$", None)]


@figure("t4-10-hydroformylation-cycle", size=(FULL, H), kind="drawing",
        alt="A ring of five stations. Rhodium with a hydrogen atom; the same with propene beside it; rhodium bound to the end of a chain of three carbon atoms; a "
            "carbon monoxide between rhodium and chain; two hydrogen atoms on the rhodium. Propene, carbon monoxide and hydrogen come in, and butanal leaves.")
def views(c):
    page(c, FULL, H)
    at = [(X + RX * math.cos(math.radians(90 - 72 * k)), Y + RY * math.sin(math.radians(90 - 72 * k))) for k in range(5)]
    wide = (1.7, 2.75, 3.75, 4.4, 4.65)
    at[1], at[4] = (at[1][0] + 0.35, at[1][1]), (2.6, at[4][1])
    at[2], at[3] = (9.6, 1.55), (3.7, 1.55)
    for (x, y), w, (one, two) in zip(at, wide, STATIONS, strict=True):
        h = 1.15 if two is None else 1.6
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, fill="#ffffff", color="ink", width=1.0)
        yy = y + 0.12 if two is None else y + 0.42
        c.text((x, yy), one, pos="center", gap=0)
        if two:
            c.text((x, y - 0.12), two, pos="center", color=GOOD, gap=0)
        words(c, x, y - h / 2 + 0.24, "L  L", colour=GREY)
    ways = [([(7.68, 7.75), (10.2, 7.4), (11.1, 6.35)], (9.6, 7.1)), ([(11.4, 4.6), (11.2, 2.25)], (10.9, 3.4)), ([(7.65, 1.55), (6.0, 1.55)], (6.83, 1.95)), ([(2.9, 2.2), (2.6, 4.8)], (3.15, 3.4)),
            ([(2.6, 6.1), (3.4, 7.4), (5.78, 7.75)], (4.0, 7.1))]
    for k, (way, (x, y)) in enumerate(ways):
        arrow(c, way, colour=METAL, width=1.8)
        c.circle((x, y), 0.25, n=30, fill=tint(METAL, 0.85), color=METAL, width=0.9)
        words(c, x, y, str(k + 1), colour=METAL)
    arrow(c, [(12.3, 8.0), (10.75, 7.15)], colour=GOOD, width=1.3)
    words(c, 12.3, 8.35, "propene", colour=GOOD)
    arrow(c, [(6.83, 0.55), (6.83, 1.4)], colour=NEW, width=1.3)
    words(c, 7.0, 0.6, "carbon monoxide", pos="right", colour=NEW)
    arrow(c, [(1.0, 3.0), (2.55, 3.55)], colour=GREY, width=1.3)
    words(c, 0.95, 2.7, "hydrogen", colour=GREY)
    arrow(c, [(2.75, 7.15), (1.5, 8.0)], colour=GOOD, width=1.3)
    words(c, 1.4, 8.35, "butanal", colour=GOOD)
    words(c, X, 4.6, ["here straight", "or branched", "is decided"], colour=NEW)
    arrow(c, [(8.0, 4.4), (10.5, 3.5)], colour=NEW, dash="dashed")
