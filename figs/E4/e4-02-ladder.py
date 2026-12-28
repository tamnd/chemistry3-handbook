"""E4, Chapter 2: the figures of the section on the ladder of oxides."""

from _e4_01 import (
    AIR,
    BACK,
    FILL,
    GREY,
    IRON,
    LINE,
    MELT,
    PALE,
    RIGHT,
    ROCK,
    arrow,
    card,
    cross,
    hook,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_02 import OXIDE, atom, formula, signed
from chb.figlib import FULL, figure

FE = "Fe0.947O"
SIDE = {"CaO": 0, "MgO": 1, "Al2O3": 0, "UO2": 1, "TiO2": 0, "SiO2": 1, "Na2O": 0, "MnO": 1, "Cr2O3": 0, "K2O": 1, "ZnO": 0, "CoO": 0, "NiO": 1, "PbO": 0, "Cu2O": 1,
        "HgO": 0}


@figure("e4-02-ladder-of-oxides", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="A ladder of seventeen oxides from calcium oxide at minus 603 kilojoules for one mole of oxygen atoms up to mercury oxide at minus 58. Iron is the violet line at minus 245. Above it stand cobalt, nickel, lead, copper and mercury, below it eleven metals.")
def ladder(c):
    """E4, Chapter 2, fig:gds-ladder."""
    page(c, FULL, 3.6)
    top, unit, x0, x1 = 8.45, 7.85 / 650, 4.55, 7.75

    def height(v):
        return top + v * unit

    rect(c, 1.35, height(OXIDE[FE]), 13.35, top, colour=None, width=0, fill=tint(IRON, 0.93), layer=BACK)
    rect(c, 1.35, height(-650), 13.35, height(OXIDE[FE]), colour=None, width=0, fill=tint(ROCK, 0.92), layer=BACK)
    c.path([(1.35, height(-650)), (1.35, top)], width=1.0)
    for v in range(0, -601, -100):
        c.segment((1.27, height(v)), (1.35, height(v)), width=0.8)
        words(c, 1.25, height(v), signed(v), pos="left")
    left(c, 0.1, 8.88, "kJ for 1 mol of oxygen atoms", colour="mutedtext")
    for x in (x0, x1):
        c.segment((x, height(-640)), (x, top - 0.1), color=LINE, width=2.2)
    shift = {"Cr2O3": 0.07, "Na2O": -0.05, "CoO": -0.06, "PbO": 0.06}
    for name, v in OXIDE.items():
        y = height(v)
        if name == FE:
            c.segment((1.35, y), (13.35, y), color=IRON, width=2.4)
            left(c, x1 + 0.2, y - 0.28, rf"iron oxide, {signed(v)}", colour=IRON)
            continue
        c.segment((x0, y), (x1, y), color=IRON if v > OXIDE[FE] else ROCK, width=1.8, layer=FILL)
        t = f"{formula(name)}, {signed(v)}"
        if SIDE[name]:
            left(c, x1 + 0.2, y + shift.get(name, 0), t)
        else:
            c.text((x0 - 0.2, y + shift.get(name, 0)), r"\strut " + t, pos="left", gap=0)
    assert len(OXIDE) == 17 == len(SIDE) + 1
    arrow(c, (11.9, height(-190)), (11.9, height(-60)), colour=IRON, width=1.8)
    words(c, 11.65, height(-215) + 0.05, "loses its oxygen to iron", colour=IRON)
    words(c, 11.9, height(-345), "keeps its oxygen", colour=ROCK)
    arrow(c, (11.9, height(-375)), (11.9, height(-505)), colour=ROCK, width=1.8)
    says(c, 13.35, 0.25, "computed from the tables of Robie and Hemingway")


@figure("e4-02-who-gives-up-oxygen", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two panels. MgO beside iron: nothing happens, the exchange would cost 324 kilojoules. NiO beside iron: iron takes the oxygen and wins 34 kilojoules.")
def gives_up(c):
    """E4, Chapter 2, fig:gds-who-gives-up."""
    page(c, FULL, 2.3)
    for x, m, title, answer in ((3.35, "Mg", "MgO beside iron", "nothing happens"), (10.1, "Ni", "NiO beside iron", "iron takes the oxygen")):
        gain = OXIDE[FE] - OXIDE[f"{m}O"]
        card(c, x - 3.25, 0.85, x + 3.25, 5.7, title, share=0.965)
        colour = ROCK if gain > 0 else MELT
        for px, name, hue in ((x - 1.95, m, colour), (x - 1.18, "O", GREY), (x + 1.75, "Fe", IRON)):
            c.circle((px, 3.9), 0.42, fill=tint(hue, 0.65), color=hue, width=1.2, layer=FILL)
            words(c, px, 3.9, name)
        c.path([(x - 0.65, 3.9), (x + 1.2, 3.9)], arrow="->", color=GREY if gain > 0 else RIGHT, width=2.0, dash="dashed" if gain > 0 else "solid")
        if gain > 0:
            cross(c, x + 0.25, 3.9, 0.26, width=2.4)
        else:
            hook(c, x + 0.25, 4.35, 0.24)
        words(c, x, 2.6, answer)
        words(c, x, 1.9, f"the exchange: {signed(gain)} kJ")
        words(c, x, 1.3, "for 1 mol of oxygen atoms", colour="mutedtext")
    says(c, 13.35, 0.4, "computed")


@figure("e4-02-nickel-changes-side", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Before: melted stone with 12 oxygen, 9 iron and 3 nickel over metal with 15 iron. After: stone with 12 oxygen and 12 iron over metal with 12 iron and 3 nickel. The number of each kind of atom is the same.")
def nickel_changes(c):
    """E4, Chapter 2, fig:gds-nickel-changes."""
    page(c, FULL, 3.1)
    pitch, spots, below = 0.68, (3, 8, 13), (1, 7, 13)
    for x0, title, after in ((1.05, "before", False), (8.05, "after", True)):
        words(c, x0 + 2.05, 7.5, title)
        rect(c, x0 - 0.4, 4.35, x0 + 4.5, 7.15, colour=ROCK, width=0.8, fill=tint(ROCK, 0.88), layer=BACK)
        rect(c, x0 - 0.4, 2.1, x0 + 4.5, 4.35, colour=IRON, width=0.8, fill=tint(IRON, 0.9), layer=BACK)
        count, metal = {"O": 0, "Fe": 0, "Ni": 0}, 0
        for i in range(24):
            row, col = divmod(i, 6)
            if (row + col) % 2:
                e = "O"
            else:
                e = "Ni" if metal in (1, 6, 10) and not after else "Fe"
                metal += 1
            count[e] += 1
            atom(c, x0 + 0.33 + col * pitch, 6.78 - row * pitch, e)
        assert count == ({"O": 12, "Fe": 12, "Ni": 0} if after else {"O": 12, "Fe": 9, "Ni": 3})
        for i in range(15):
            row, col = divmod(i, 5)
            e = "Ni" if after and i in below else "Fe"
            atom(c, x0 + 0.33 + (col + 0.5) * pitch, 3.9 - row * pitch, e)
        for y, t in ((1.65, "stone: 12 O, 12 Fe" if after else "stone: 12 O, 9 Fe, 3 Ni"), (1.1, "metal: 12 Fe, 3 Ni" if after else "metal: 15 Fe")):
            words(c, x0 + 2.05, y, t)
    assert len(spots) == len(below) == 3
    arrow(c, (5.85, 4.75), (7.35, 4.75), width=2.0)
    for x, y0, y1, e in ((6.15, 3.0, 4.1, "3 Fe"), (7.05, 4.1, 3.0, "3 Ni")):
        c.path([(x, y0), (x, y1)], arrow="->", color=IRON if e == "3 Fe" else MELT, width=1.8)
        words(c, x - 0.02, 2.6, e)
    left(c, 0.65, 0.35, r"melted stone is green, metal is violet", colour="mutedtext")
    says(c, 13.35, 0.35, "counted")


@figure("e4-02-check-which-metal-first", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A short ladder of three invented metals: P at minus 500, Q at minus 300, R at minus 100 kilojoules for one mole of oxygen atoms. Beside it a closed vessel with 1 mol of each metal and 1.5 mol of oxygen atoms.")
def check_first(c):
    """E4, Chapter 2, fig:gds-check-first."""
    page(c, FULL, 2.3)
    left(c, 0.1, 5.45, "kJ for 1 mol of oxygen atoms", colour="mutedtext")
    for x in (2.0, 4.6):
        c.segment((x, 0.7), (x, 5.0), color=LINE, width=2.2)
    for name, v in (("P", -500), ("Q", -300), ("R", -100)):
        y = 4.95 + v * 0.0078
        c.segment((2.0, y), (4.6, y), color=GREY, width=2.0)
        words(c, 1.6, y, name)
        left(c, 4.8, y, signed(v))
    rect(c, 7.6, 1.2, 13.0, 4.9, colour=LINE, width=1.6, fill=tint(AIR, 0.92), layer=BACK)
    words(c, 10.3, 5.3, "a closed vessel", colour="mutedtext")
    for x, name in ((8.5, "P"), (10.3, "Q"), (12.1, "R")):
        rect(c, x - 0.7, 3.4, x + 0.7, 4.4, colour=GREY, width=0.9, fill=PALE, layer=FILL)
        words(c, x, 3.9, f"1 mol {name}")
    words(c, 10.3, 2.2, "1.5 mol oxygen atoms")
    says(c, 13.35, 0.4, "invented")
