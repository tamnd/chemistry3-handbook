"""E4, Chapter 7: stones, grains and events. The drawings show no real stone. The ages are those of the text and of Kusiak 2023."""

from _e4_rbd import (
    BAD,
    BLACK,
    FILL,
    FULL,
    GREY,
    INK,
    MARK,
    MELT,
    OXYGEN,
    W,
    ball,
    blob,
    bold,
    card,
    figure,
    lines,
    math,
    np,
    page,
    rect,
    tint,
    waves,
    way,
    words,
)
from _e4_wcl import ARGON, LEAD, SAND, grains, zircon


@figure("e4-07-opening-grain-in-a-sandstone", size=(FULL, 3.4), aspect="auto", kind="story",
        alt="A piece of sandstone made of round grains of quartz. One small violet grain sits among them, and beside the stone it is drawn much larger: a prism with pointed ends, marked U and Pb. Below, a line of time from 4600 million years ago to today. The grain grows at 4404, close to the birth of the Earth, and the river lays down the sand only at about 3000.")
def opening(c):
    """E4, Chapter 7, fig:wcl-opening."""
    page(c, FULL, 3.4)
    grains(c, 0.4, 3.6, 5.8, 8.3, r=0.42, skip=((3.0, 5.7, 0.55),))
    zircon(c, 3.0, 5.7, 0.36, 0.5)
    c.circle((3.0, 5.7), 0.5, color=INK, width=1.3, layer=MARK)
    c.segment((3.2, 6.16), (8.6, 8.35), color=GREY, width=0.8, dash="dashed", layer=MARK)
    c.segment((3.2, 5.24), (8.6, 3.75), color=GREY, width=0.8, dash="dashed", layer=MARK)
    c.circle((9.4, 6.05), 2.4, color=INK, fill="white", width=1.3, layer=MARK)
    zircon(c, 9.4, 6.05, 2.0, 0.5, layer=MARK)
    for x, y, a in ((8.5, 5.75, "U"), (9.2, 6.35, "Pb"), (10.2, 6.1, "U"), (9.6, 5.6, "Pb")):
        ball(c, x, y, 0.27, LEAD if a == "U" else BLACK, a, layer=MARK)
    words(c, 3.1, 3.2, "sandstone, with quartz")
    words(c, 9.4, 3.2, "one zircon, much larger")
    at = lambda ma: 12.9 - 12.3 * ma / 4600  # noqa: E731
    way(c, (0.4, 1.5), (13.3, 1.5), width=1.4)
    for ma, text, up, x, color in ((4540, "the Earth, 4540", False, 0.4, GREY), (4404, "the grain grows, 4404", True, 0.8, LEAD),
                                   (3000, "a river lays down the sand, about 3000", False, 3.7, SAND), (0, "today", True, 12.4, INK)):
        c.segment((at(ma), 1.3), (at(ma), 1.7), color=color, width=2.2, layer=MARK)
        words(c, x, 2.05 if up else 0.9, text, pos="right", color=INK)
    words(c, W / 2, 0.35, "millions of years before today", color=GREY)


@figure("e4-07-three-events-three-ages", size=(FULL, 3.3), aspect="auto", kind="story",
        alt="Four pictures of one invented stone. First a melt sets, and a violet zircon starts its clock 1500 million years ago. Then hot melt comes near, and the argon clock of a mica starts 800 million years ago. Then rain and a river make sand of the stone, 500 million years ago, and no clock starts. Last a hand lens over the stone today, and no clock starts. Below, the four events stand on one line of time.")
def events(c):
    """E4, Chapter 7, fig:wcl-three-events."""
    page(c, FULL, 3.3)
    names = (["1. A melt sets"], ["2. Hot rock", "comes near"], ["3. River and", "sand"], ["4. Somebody", "picks it up"])
    say = ((["zircon starts:", "1500 Ma"], LEAD), (["argon in mica", "starts: 800 Ma"], ARGON), (["no clock starts,", "500 Ma"], GREY), (["no clock starts,", "today"], GREY))
    step = 3.4
    for k in range(4):
        x = 0.1 + step * k
        card(c, x, 2.15, x + 3.16, 8.25)
        lines(c, x + 0.15, 7.9, names[k], step=0.45)
        lines(c, x + 0.15, 3.0, say[k][0], step=0.45, color=say[k][1] if say[k][1] != GREY else INK)
    # 1: a melt with crystals
    c.polygon(blob(1.68, 5.3, 1.35, 5, n=16, rough=0.08), fill=tint(MELT, 0.55), color=MELT, width=1.2, layer=FILL)
    zircon(c, 1.3, 5.7, 0.42, 0.4, layer=MARK)
    zircon(c, 2.2, 4.9, 0.36, -0.7, layer=MARK)
    c.polygon([(0.95, 4.45), (1.65, 4.6), (1.55, 4.95), (0.9, 4.8)], fill=tint(ARGON, 0.6), color=ARGON, width=1.0, layer=MARK)
    c.polygon([(1.95, 5.75), (2.55, 5.9), (2.45, 6.2), (1.9, 6.05)], fill=tint(ARGON, 0.6), color=ARGON, width=1.0, layer=MARK)
    # 2: the solid stone beside a new melt
    x = 3.5
    rect(c, x + 0.15, 4.0, x + 1.9, 6.6, color=GREY, fill=tint(GREY, 0.75))
    c.polygon([(x + 1.9, 4.0), (x + 3.0, 4.0), (x + 3.0, 6.2), (x + 2.3, 6.5), (x + 1.9, 6.0)], fill=tint(MELT, 0.25), color=MELT, width=1.2, layer=FILL)
    zircon(c, x + 0.65, 5.9, 0.36, 0.4, layer=MARK)
    for dy in (0, 1.0):
        c.polygon([(x + 0.4, 4.4 + dy * 0.75), (x + 1.2, 4.55 + dy * 0.75), (x + 1.1, 4.85 + dy * 0.75), (x + 0.35, 4.7 + dy * 0.75)], fill=tint(ARGON, 0.6), color=ARGON, width=1.0, layer=MARK)
    for y in (4.5, 5.2, 5.9):
        way(c, (x + 1.95, y), (x + 1.4, y), color=MELT, width=1.6)
    # 3: a hill, a river, sand
    x = 6.9
    c.polygon([(x + 0.15, 4.0), (x + 0.15, 6.4), (x + 0.9, 6.2), (x + 1.6, 5.0), (x + 1.9, 4.0)], fill=tint(GREY, 0.75), color=GREY, width=1.0, layer=FILL)
    waves(c, x + 1.55, x + 3.0, 5.15, step=0.5)
    waves(c, x + 1.7, x + 3.0, 4.95, step=0.5)
    rng = np.random.default_rng(4)
    for _ in range(46):
        a, b = rng.uniform(x + 1.95, x + 3.0), rng.uniform(4.05, 4.7)
        c.circle((a, b), 0.07, color=SAND, fill=tint(SAND, 0.4), width=0.5, layer=MARK)
    zircon(c, x + 2.45, 4.35, 0.2, 0.3, layer=MARK)
    zircon(c, x + 0.6, 5.2, 0.3, 0.4, layer=MARK)
    # 4: a stone under a hand lens
    x = 10.3
    c.polygon(blob(x + 1.55, 4.9, 1.1, 8, flat=0.7), fill=tint(SAND, 0.6), color=SAND, width=1.2, layer=FILL)
    c.circle((x + 1.75, 5.35), 0.75, color=INK, width=2.0, layer=MARK)
    c.segment((x + 2.25, 5.9), (x + 2.85, 6.6), color=INK, width=4.0, layer=MARK)
    zircon(c, x + 1.75, 5.35, 0.4, 0.3, layer=MARK)
    at = lambda ma: 12.9 - 12.2 * ma / 1600  # noqa: E731
    way(c, (0.4, 1.1), (13.3, 1.1), width=1.4)
    for k, ma in enumerate((1500, 800, 500, 0)):
        u = at(ma)
        c.circle((u, 1.1), 0.24, color=(LEAD, ARGON, GREY, GREY)[k], fill="white", width=1.8, layer=MARK)
        words(c, u, 1.1, str(k + 1))
        words(c, u, 0.45, "today" if ma == 0 else f"{ma} Ma")


@figure("e4-07-three-views-a-clock", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a violet prism with pointed ends, a fifth of a millimetre long. What the ions do: rows of zirconium and oxide ions with one large uranium ion in a seat of zirconium, and beside it a second picture of the same seat with a lead ion and eight small helium atoms around it. How it is written: uranium-238 becomes lead-206, eight helium-4 and six electrons, and the number of mothers is N0 times e to the minus lambda t.")
def views(c):
    """E4, Chapter 7, fig:wcl-three-views."""
    page(c, FULL, 2.9)
    for x0, x1, t in ((0.05, 3.55, "you see"), (3.75, 9.15, "the ions"), (9.35, W - 0.05, "you write")):
        card(c, x0, 0.1, x1, 7.25)
        bold(c, (x0 + x1) / 2, 6.85, t)
    zircon(c, 1.8, 4.2, 1.35, 1.1)
    c.segment((0.6, 1.75), (3.0, 1.75), width=1.4)
    for u in (0.6, 3.0):
        c.segment((u, 1.62), (u, 1.88), width=1.4)
    words(c, 1.8, 1.25, "0.2 mm")
    words(c, 1.8, 0.6, "a grain of zircon")
    for k, (x0, guest, color, head) in enumerate(((3.95, "U", LEAD, "on day one"), (6.75, "Pb", BLACK, "much later"))):
        for i in range(3):
            for j in range(4):
                u, v = x0 + 0.42 + 0.78 * i, 2.35 + 0.98 * j
                if (i, j) == (1, 2):
                    ball(c, u, v, 0.42, color, guest, layer=MARK)
                else:
                    ball(c, u, v, 0.24, GREY)
                if i < 2:
                    c.circle((u + 0.39, v - 0.49), 0.15, color=OXYGEN, fill=tint(OXYGEN, 0.6), width=0.8, layer=FILL)
        if k:
            for a in range(8):
                t = 2 * math.pi * a / 8 + 0.25
                c.circle((x0 + 1.2 + 0.68 * math.cos(t), 4.31 + 0.68 * math.sin(t)), 0.09, color=BAD, fill="white", width=1.0, layer=MARK)
        words(c, x0 + 1.2, 6.2, head)
    way(c, (6.24, 4.31), (6.7, 4.31), width=1.8)
    ball(c, 4.15, 1.3, 0.17, GREY)
    words(c, 4.42, 1.3, "Zr$^{4+}$", pos="right")
    c.circle((5.8, 1.3), 0.13, color=OXYGEN, fill=tint(OXYGEN, 0.6), width=0.8, layer=FILL)
    words(c, 6.05, 1.3, "O$^{2-}$", pos="right")
    c.circle((7.2, 1.3), 0.09, color=BAD, fill="white", width=1.0, layer=MARK)
    words(c, 7.4, 1.3, "helium", pos="right")
    words(c, 6.45, 0.55, "one mother becomes one daughter")
    lines(c, 9.65, 5.7, ["$^{238}$U $\\rightarrow$ $^{206}$Pb", "\\quad +\\ 8 $^{4}$He", "\\quad +\\ 6 e$^-$"], step=0.62)
    words(c, 9.65, 3.1, "$N = N_0\\, e^{-\\lambda t}$", pos="right")
    lines(c, 9.65, 1.95, ["half of the mothers", "decay in 4468", "million years"], step=0.5)


@figure("e4-07-uranium-has-a-seat", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Three drawings of one seat in a crystal of zircon, a dashed circle with the radius 84 pm between four of its eight oxide ions. Zirconium 4+ fills it. Uranium 4+ with 100 pm is a little too large and presses on the oxide ions. Lead 2+ with 129 pm is much too large, and its charge is wrong.")
def seat(c):
    """E4, Chapter 7, fig:wcl-seat."""
    page(c, FULL, 2.7)
    scale = 0.0088                                           # cm for one picometre
    for k, (ion, pm, color, say) in enumerate((("Zr$^{4+}$", 84, GREY, ["84 pm, charge 4+", "it lives here"]), ("U$^{4+}$", 100, LEAD, ["100 pm, charge 4+", "a tight guest"]),
                                               ("Pb$^{2+}$", 129, BLACK, ["129 pm, charge 2+", "it stays outside"]))):
        x, y = 2.25 + 4.48 * k, 4.1
        d = 1.38
        for a in (1, -1):
            for b in (1, -1):
                ball(c, x + a * d, y + b * d, 0.62, OXYGEN, "O$^{2-}$", k=0.8)
        c.circle((x, y), pm * scale, color=color, fill=tint(color, 0.6), width=1.4, layer=MARK)
        c.circle((x, y), 84 * scale, color=BAD, width=1.3, dash="dashed", layer=MARK)
        words(c, x, y, ion)
        lines(c, x, 1.25, say, step=0.5, pos="center")
    words(c, W / 2, 0.2, "dashed: the seat, as large as Zr$^{4+}$; four of the eight oxide ions are drawn", color=GREY)


@figure("e4-07-zircon-with-rings", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="A polished cut through a violet zircon grain. Its dark core has fine rings, and a pale rim has grown round it. A beam meets a small round spot in the core, beside it the words 4374 million years. A second beam meets a spot in the rim, about 3400 million years. Below, a whole grain heated at once gives a mean that is the age of nothing.")
def rings(c):
    """E4, Chapter 7, fig:wcl-rings."""
    page(c, FULL, 2.7)
    x, y = 6.1, 3.3
    zircon(c, x, y, 4.0, 0.0, k=0.85, width=1.6)
    for s, k in ((2.75, 0.45), (2.3, 0.55), (1.85, 0.45), (1.4, 0.55), (0.95, 0.45)):
        zircon(c, x - 0.25, y, s, 0.0, k=k, width=0.8)
    for u, v, color in ((x - 0.35, y + 0.05, MELT), (x + 3.2, y - 0.05, MELT)):
        c.circle((u, v), 0.24, color=INK, fill="white", width=1.4, layer=MARK)
        way(c, (u + 0.75, 6.1), (u + 0.1, v + 0.32), color=color, width=2.2, layer=MARK)
    lines(c, 6.7, 6.45, ["a beam into the core:"], pos="center")
    words(c, 11.2, 6.45, "a beam into the rim:")
    bold(c, 5.0, 5.9, "4374 Ma", color=LEAD)
    bold(c, 11.45, 5.9, "about 3400 Ma", color=LEAD)
    words(c, 0.2, 5.4, "the old core", pos="right")
    c.segment((1.7, 5.15), (4.3, 3.9), color=GREY, width=0.9, layer=MARK)
    words(c, 0.2, 1.2, "the later rim", pos="right")
    c.segment((1.9, 1.45), (3.35, 2.6), color=GREY, width=0.9, layer=MARK)
    words(c, W / 2, 0.45, "The whole grain at once would give a mean, the age of nothing.")


@figure("e4-07-atoms-that-wander", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="Two pieces of one crystal, each a lattice of grey dots with five green argon atoms. In the hot one arrows lead an argon atom from gap to gap to the edge, and two more are already outside. In the cold one each argon atom sits in the gap where it was born.")
def wander(c):
    """E4, Chapter 7, fig:wcl-wander."""
    page(c, FULL, 3.0)
    d = 0.72
    for x0 in (0.55, 8.0):
        for i in range(8):
            for j in range(7):
                c.circle((x0 + 0.1 + d * i * 0.92, 1.75 + d * j), 0.13, color=GREY, fill=tint(GREY, 0.5), width=0.7, layer=FILL)
    gap = lambda x0, i, j: (x0 + 0.1 + 0.92 * d * (i + 0.5), 1.75 + d * (j + 0.5))  # noqa: E731
    trail = [(3, 2), (4, 2), (4, 3), (5, 3), (6, 3), (6, 4), (7, 4)]
    pts = [gap(0.55, *p) for p in trail]
    for p, q in zip(pts, pts[1:], strict=False):
        way(c, p, q, color=ARGON, width=1.5, layer=MARK)
    c.circle(pts[0], 0.2, color=ARGON, width=1.2, dash="dashed", layer=MARK)
    for p in (pts[-1], gap(0.55, 7.35, 1.4), gap(0.55, 7.0, 5.2), gap(0.55, 1, 4)):
        c.circle(p, 0.2, color=ARGON, fill=tint(ARGON, 0.35), width=1.2, layer=MARK)
    for p in ((1, 1), (3, 2), (5, 4), (2, 4), (6, 1)):
        c.circle(gap(8.0, *p), 0.2, color=ARGON, fill=tint(ARGON, 0.35), width=1.2, layer=MARK)
    words(c, 2.95, 7.05, r"\textbf{hot:} it wanders and gets out", color=INK)
    words(c, 10.4, 7.05, r"\textbf{cold:} it stays where it was born", color=INK)
    c.circle((3.2, 0.55), 0.2, color=ARGON, fill=tint(ARGON, 0.35), width=1.2, layer=MARK)
    words(c, 3.55, 0.55, "argon, born from potassium", pos="right")
    c.circle((8.7, 0.55), 0.13, color=GREY, fill=tint(GREY, 0.5), width=0.7, layer=FILL)
    words(c, 9.0, 0.55, "the ions of the crystal", pos="right")
