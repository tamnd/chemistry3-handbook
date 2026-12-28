"""E4, Chapter 9, Section 9.6 and the summary: a grain in the beaker and on the hill, and who goes where between the rain and the sea."""

# names
from _e4_wea import BLUE, CALC, CLAY, FULL, GREY, KFS, LINE, METAL, PLAG, QUARTZ, RUST, W, BACK, FILL, MAIN, arrow, cloud, drop, figure, grain, page, panel, rect, soft, tint, words
# end


@figure("e4-09-beaker-and-hill", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Left, a beaker with much water, a stirrer and clean grains far apart. Right, grains packed in the ground with skins of clay and rust and thin films of water between them, and a root channel where most of the water runs.")
def two_places(c):
    page(c, FULL, 2.8)
    h = 2.54 * 2.8
    panel(c, 0.2, 0.2, 6.5, h - 0.2, r"\textbf{in the beaker}")
    panel(c, 6.9, 0.2, W - 0.2, h - 0.2, r"\textbf{on the hill}")
    rect(c, 1.0, 1.0, 4.2, 4.9, colour=BLUE, width=0, fill=tint(BLUE, 0.85), layer=BACK)
    c.path([(0.9, 5.7), (1.0, 5.6), (1.0, 1.0), (4.2, 1.0), (4.2, 5.6), (4.3, 5.7)], color=METAL, width=1.6)
    c.segment((1.0, 4.9), (4.2, 4.9), color=BLUE, width=1.2)
    c.segment((2.6, 5.9), (2.6, 1.9), color=METAL, width=2.0)
    c.segment((2.0, 1.9), (3.2, 1.9), color=METAL, width=4.0)
    for x, y, r, t in ((1.65, 3.9, 0.3, 0.3), (3.5, 3.3, 0.33, 1.4), (1.7, 2.6, 0.26, 2.2), (3.6, 4.35, 0.25, 0.9), (3.65, 2.35, 0.24, 2.9)):
        grain(c, x, y, r, PLAG, turn=t)
    for y, t, p in ((4.5, ["much fresh", "water"], (4.0, 4.65)), (3.3, ["clean", "faces"], (3.85, 3.3)), (1.9, ["a stirrer"], (3.25, 1.9))):
        words(c, 4.65, y, t, pos="right")
        c.segment((4.6, y), p, color=LINE, width=0.8)
    # the ground: grains of three minerals, each with a skin
    x0, x1, y0, y1 = 7.2, 11.0, 1.0, 5.7
    rect(c, x0, y0, x1, y1, colour=LINE, width=1.0, fill=tint(CLAY, 0.72), layer=BACK)
    c.path(soft([(8.75, y1), (8.9, 4.6), (8.6, 3.6), (8.95, 2.5), (8.8, y0), (9.15, y0), (9.3, 2.5), (8.95, 3.6), (9.25, 4.6), (9.1, y1)], closed=False), closed=True, color=BLUE, width=0.8, fill=tint(BLUE, 0.7), layer=FILL)
    for x, y, r, t, k in ((7.75, 5.1, 0.4, 0.2, PLAG), (8.3, 4.25, 0.33, 1.1, QUARTZ), (7.6, 3.95, 0.33, 2.0, KFS), (8.05, 3.2, 0.4, 0.7, PLAG), (7.65, 2.35, 0.33, 1.7, QUARTZ), (8.4, 2.35, 0.34, 2.6, PLAG), (8.0, 1.5, 0.35, 0.4, KFS),
                          (9.8, 5.1, 0.42, 1.9, QUARTZ), (10.55, 4.6, 0.33, 0.5, PLAG), (9.75, 4.05, 0.38, 2.8, PLAG), (10.5, 3.6, 0.35, 1.3, QUARTZ), (9.75, 3.0, 0.36, 0.1, KFS), (10.5, 2.6, 0.36, 2.3, PLAG), (9.75, 1.95, 0.37, 1.0, PLAG), (10.45, 1.5, 0.33, 0.6, QUARTZ)):
        grain(c, x, y, r + 0.07, RUST, turn=t, share=0.35, width=0)
        grain(c, x, y, r - 0.02, k, turn=t, layer=MAIN)
    for y, t, p in ((5.0, ["water runs", "in one way"], (9.12, 4.75)), (3.4, ["a skin of", "clay, rust"], (10.86, 3.75)), (1.75, ["a wet film,", "nearly full"], (10.1, 2.32))):
        words(c, 11.3, y, t, pos="right")
        c.segment((11.25, y), p, color=LINE, width=0.8)


@figure("e4-09-summary-rain-clay-river", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A slope from a hill to the sea. Rain with carbon dioxide falls on granite. Quartz, clay and rust stay on the hill. A river takes calcium, sodium, potassium, silica and hydrogencarbonate to the sea. There shells become limestone, and one carbon dioxide goes back to the air.")
def summary(c):
    page(c, FULL, 3.0)
    top = [(0.2, 5.0), (2.6, 4.9), (4.6, 3.9), (6.6, 2.8), (8.9, 2.3)]
    s = soft(top)
    c.path([(0.2, 0.2), *s, (9.4, 0.86), (W - 0.2, 0.86), (W - 0.2, 0.2)], closed=True, color=LINE, width=1.0, fill=tint(GREY, 0.75), layer=BACK)
    c.path([*s, *reversed([(u, v - 0.8) for u, v in s])], closed=True, color=None, width=0, fill=tint(CLAY, 0.45), layer=BACK)
    c.path([(8.9, 2.3), (9.4, 0.86), (W - 0.2, 0.86), (W - 0.2, 2.3)], closed=True, color=BLUE, width=1.0, fill=tint(BLUE, 0.75), layer=FILL)
    rect(c, 9.4, 0.45, W - 0.2, 0.86, colour=CALC, width=1.0, fill=tint(CALC, 0.5), layer=FILL)
    cloud(c, 2.4, 6.55, 1.2)
    words(c, 2.5, 6.6, r"$\mathrm{CO_2}$ and rain")
    for x in (1.4, 2.4, 3.4):
        drop(c, x, 5.65, 0.13)
    words(c, 1.65, 4.5, "clay, quartz, rust")
    words(c, 2.4, 2.2, ["granite with feldspar", "and biotite"])
    c.path(soft([(4.4, 4.2), (6.6, 3.0), (8.8, 2.45)]), arrow="->", color=BLUE, width=2.4)
    words(c, 5.9, 4.35, r"$\mathrm{Na^+}$, $\mathrm{K^+}$, $\mathrm{Ca^{2+}}$, $\mathrm{Mg^{2+}}$,", pos="right")
    words(c, 6.7, 3.85, r"silica and $\mathrm{HCO_3^-}$", pos="right")
    words(c, 11.2, 1.65, "sea with shells")
    words(c, 11.5, 0.65, "limestone", gap=0)
    arrow(c, 11.9, 2.4, 11.9, 5.7, colour=METAL)
    words(c, 11.95, 6.2, [r"a part of the $\mathrm{CO_2}$", "goes back"])
