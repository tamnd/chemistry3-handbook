"""E4, Chapter 4: the figures of the section on the first drops, and the drawing of the lab."""

from _e4_01 import (
    BACK,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    arrow,
    curve,
    dot,
    lead,
    left,
    mark,
    page,
    plot,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import (
    LOOP,
    PLAGIOCLASE,
    WATER,
    cut_corners,
    first_crystals,
    grain,
    grains,
    last_melt,
    shrink,
    table,
)
from chb.figlib import FULL, figure

SODA = "#3E4A6B"
DYE = "#9C2C6B"


@figure("e4-04-loop-of-a-solid-solution", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="The melting map of plagioclase. Both lines begin at 1118 degrees at albite and end at 1553 degrees at anorthite. The upper line is the liquidus, the melt; the lower one is the solidus, the crystals. At 1350 degrees a level line has the melt at 23 percent of anorthite and the crystals at 64 percent. The rock has 40 percent.")
def loop(c):
    """E4, Chapter 4, fig:fdr-loop."""
    page(c, FULL, 3.5)
    at = plot(c, (1.7, 1.75, 12.6, 7.7), (0, 100), (1100, 1600), (0, 20, 40, 60, 80, 100), (1100, 1200, 1300, 1400, 1500, 1600), "anorthite in percent by mass", "temperature in °C")
    ws = [k for k in range(101)]
    c.path([at(w, first_crystals(w)) for w in ws] + [at(w, last_melt(w)) for w in reversed(ws)], closed=True, color=None, width=0, fill=tint(MELT, 0.8), layer=BACK)
    curve(c, at, first_crystals, 0, 100, colour=MELT, width=2.0)
    curve(c, at, last_melt, 0, 100, colour=PLAGIOCLASE, width=2.0)
    for w, a, b in LOOP:
        dot(c, *at(w, a), MELT, 0.075)
        dot(c, *at(w, b), PLAGIOCLASE, 0.075)
    words(c, *at(22, 1540), "all melt", colour=MELT)
    words(c, *at(78, 1180), "all crystals", colour=PLAGIOCLASE)
    words(c, *at(57, 1405), "melt and crystals")
    left(c, *at(1.5, 1455), "liquidus: the melt", colour=MELT)
    lead(c, at(17, 1437), at(22, first_crystals(22) + 6))
    words(c, *at(70, 1262), "solidus: the crystals", colour=PLAGIOCLASE)
    lead(c, at(66, 1280), at(63, last_melt(63) - 6))
    melt, crystals = (next(w / 10 for w in range(1, 1000) if f(w / 10) >= 1350) for f in (first_crystals, last_melt))
    c.segment(at(melt, 1350), at(crystals, 1350), color=LINE, width=2.2, layer=MARK)
    c.segment(at(40, 1100), at(40, 1500), color=GREY, width=1.1, dash="dashed")
    words(c, *at(40, 1525), "rock: 40")
    for w, dx in ((melt, -0.42), (crystals, 0.42)):
        x, y = at(w, 1350)
        mark(c, x, y, r=0.1)
        words(c, x + dx, y - 0.02, f"{w:.0f}")
    left(c, at(41, 0)[0], at(0, 1325)[1], "1350 °C")
    words(c, 1.85, 0.95, "albite", colour=SODA)
    words(c, 12.25, 0.95, "anorthite", colour=PLAGIOCLASE)
    assert abs(melt - 23) < 0.6 and abs(crystals - 64) < 0.6
    says(c, 13.35, 0.35, "measured by Bowen 1913, read from a printed figure")


@figure("e4-04-first-melt-last-crystal", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Three bars of 100 percent. The first melt at 1230 degrees has 8 percent anorthite and 92 percent albite. The rock has 40 and 60. The last crystal at 1420 degrees has 75 percent anorthite and 25 percent albite.")
def first_last(c):
    """E4, Chapter 4, fig:fdr-first-last."""
    page(c, FULL, 2.35)
    x0, x1 = 3.9, 13.2
    for i, (name, part) in enumerate(((["first melt", "at 1230 °C"], 8), ("rock", 40), (["last crystal", "at 1420 °C"], 75))):
        y, x = 4.55 - 1.3 * i, x0 + (x1 - x0) * part / 100
        left(c, 0.3, y, name)
        rect(c, x0, y - 0.42, x, y + 0.42, colour=PLAGIOCLASE, width=0.9, fill=tint(PLAGIOCLASE, 0.6), layer=FILL)
        rect(c, x, y - 0.42, x1, y + 0.42, colour=SODA, width=0.9, fill=tint(SODA, 0.4), layer=FILL)
        words(c, (x0 + x) / 2, y, str(part))
        words(c, (x + x1) / 2, y, str(100 - part))
    for x, t, colour, k in ((3.9, "anorthite, with calcium", PLAGIOCLASE, 0.6), (8.9, "albite, with sodium", SODA, 0.4)):
        rect(c, x, 5.42, x + 0.4, 5.72, colour=colour, width=0.8, fill=tint(colour, k), layer=FILL)
        left(c, x + 0.55, 5.57, t)
    left(c, 0.3, 5.57, "in percent by mass", colour="mutedtext")
    says(c, 13.35, 0.4, "measured, read from a printed figure")
    assert abs(first_crystals(8) - 1230) < 12 and abs(last_melt(75) - 1420) < 20


def cup(c, x, y, w, h, level=0.0, colour=DYE, share=0.5):
    """An open cup with its bottom at (x, y), wider at the top. level is the height of the liquid."""
    a, b = 0.42 * w, 0.5 * w
    if level:
        k = a + (b - a) * level / h
        c.path([(x - a, y), (x + a, y), (x + k, y + level), (x - k, y + level)], closed=True, color=colour, width=0.6, fill=tint(colour, share), layer=FILL)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], color=LINE, width=1.6, layer=MAIN)


def filter_with_ice(c, x, y, w, share, seed, channel=0.35, step=0.42):
    """A paper filter in its holder, with its tip at (x, y), and a block of ice in it. share says how pale the brine in the channels is."""
    h = 0.95 * w
    c.path([(x - w / 2 - 0.12, y + h), (x - 0.18, y - 0.06), (x + 0.18, y - 0.06), (x + w / 2 + 0.12, y + h)], color=GREY, width=2.4, layer=MAIN)
    c.path([(x - w / 2, y + h), (x, y + 0.02), (x + w / 2, y + h)], color="#B9A98C", width=1.4, layer=MARK)
    inner = [(x - 0.36 * w, y + 0.74 * h), (x - 0.14 * w, y + 0.33 * h), (x + 0.14 * w, y + 0.33 * h), (x + 0.36 * w, y + 0.74 * h), (x + 0.36 * w, y + 1.2 * h), (x - 0.36 * w, y + 1.2 * h)]
    c.path(inner, closed=True, color=DYE if channel else GREY, width=0.6, fill=tint(DYE, share), layer=BACK)
    for p in grains(inner, step, seed):
        grain(c, shrink(cut_corners(p, 0.15), 1 - channel * 0.35), WATER, 0.86, 0.5)


def drop(c, x, y, share, r=0.11):
    c.path([(x, y + 2.1 * r), (x + 0.8 * r, y + 0.5 * r), (x + r, y), (x + 0.7 * r, y - 0.7 * r), (x, y - r), (x - 0.7 * r, y - 0.7 * r), (x - r, y), (x - 0.8 * r, y + 0.5 * r)],
           closed=True, color=DYE, width=0.6, fill=tint(DYE, share), layer=MARK)


@figure("e4-04-salt-leaves-first", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Three moments of a block of coloured frozen salt water in a paper filter above a cup. First, dark brine sits between the crystals, and dark drops fall. Then the drops are paler. At the end the ice that stays is nearly without colour, and so are the drops.")
def salt_ice(c):
    """E4, Chapter 4, fig:fdr-salt-ice."""
    page(c, FULL, 2.95)
    for i, (name, ice, fall, level) in enumerate((("the first drops", 0.05, 0.05, 0.12), ("later", 0.55, 0.5, 0.45), ("the last ice", 0.93, 0.88, 0.85))):
        x = 2.0 + 4.0 * i
        filter_with_ice(c, x, 3.35, 2.1, ice, 5, channel=(0.5, 0.36, 0.2)[i])
        drop(c, x, 2.85, fall)
        drop(c, x, 2.4, fall)
        cup(c, x, 1.15, 1.7, 1.05, level, share=(0.1, 0.35, 0.55)[i])
        words(c, x, 6.75, name)
        if i < 2:
            arrow(c, (x + 1.65, 4.0), (x + 2.35, 4.0), width=1.8)
    left(c, 11.45, 4.4, ["ice:", "no salt"], colour=WATER)
    lead(c, (11.4, 4.45), (10.55, 4.75))
    left(c, 11.45, 2.65, "pale drops", colour=DYE)
    left(c, 3.0, 5.95, ["brine between", "the crystals"], colour=DYE)
    lead(c, (2.95, 5.9), (2.3, 5.2))
    left(c, 2.35, 2.65, "dark drops", colour=DYE)
    says(c, 13.35, 0.4, "drawn")


CLING = 25.0


@figure("e4-04-first-tenth-second-tenth", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Ten columns, one for each tenth of the melt, with the salt in percent: 10, 5, 2.5, 1.25, 0.63 and so on, each half of the one before. A dashed line at 2 percent is the whole cup. Under the first five columns is an empty box for your own numbers.")
def tenths(c):
    """E4, Chapter 4, fig:fdr-tenths."""
    page(c, FULL, 3.1)
    k = CLING / (25 + CLING)
    x0, x1, y0, y1 = 1.9, 12.9, 2.6, 6.7
    at = plot(c, (x0, y0, x1, y1), (0.4, 10.6), (0, 12), (), (0, 2, 4, 6, 8, 10, 12), "", "salt in percent")
    for n in range(1, 11):
        v = 20 * k ** (n - 1) * (1 - k)
        a, b = at(n - 0.33, 0), at(n + 0.33, v)
        rect(c, *a, *b, colour=DYE, width=0.9, fill=tint(DYE, min(0.9, 0.2 + 0.11 * n)), layer=FILL)
        words(c, at(n, 0)[0], b[1] + (0.24 if n != 4 else 0.62), f"{v:g}" if n < 5 else f"{v + 1e-9:.2f}")
        words(c, at(n, 0)[0], y0 - 0.32, str(n))
        if n < 6:
            rect(c, at(n - 0.36, 0)[0], 1.0, at(n + 0.36, 0)[0], 1.55, colour=GREY, width=1.0)
    c.segment((x0, at(0, 2)[1]), (x1, at(0, 2)[1]), color=LINE, width=1.3, dash="dashed", layer=MARK)
    words(c, at(9, 0)[0], at(0, 2)[1] + 0.27, "whole cup: 2")
    c.text((x0 - 0.15, y0 - 0.32), r"\strut tenth", pos="left", gap=0, color="mutedtext")
    c.text((x0 - 0.15, 1.27), r"\strut yours", pos="left", gap=0)
    left(c, at(3, 0)[0], 5.7, "25 g of brine cling to the ice")
    says(c, 13.35, 0.4, "computed, model")


@figure("e4-04-check-richer-or-poorer", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A table of four solids and one substance each. A: olivine, a tenth of its metal is iron; iron. B: plagioclase with 60 percent anorthite; anorthite. C: diopside with 20 percent anorthite; anorthite. D: diopside and anorthite, just like the lowest point; anorthite.")
def direction(c):
    """E4, Chapter 4, fig:fdr-check-direction."""
    page(c, FULL, 2.0)
    table(c, 0.6, 4.95, (1.0, 8.4, 2.9), 0.74, ("", "solid", "we ask for"),
          (("A", "olivine, a tenth of its metal is iron", "iron"), ("B", "plagioclase with 60 percent anorthite", "anorthite"),
           ("C", "diopside with 20 percent anorthite", "anorthite"), ("D", "diopside and anorthite, just like the lowest point", "anorthite")),
          ("#5B8C2A", "#4F86C6", "#7A4A24", "#8A8478"))
    says(c, 13.35, 0.4, "our choice of cases")


@figure("e4-04-lab-ice-in-a-filter", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="The plan of the lab. Left, a tray with a rim, and on it a filter holder with a block of ice on the cup for the first tenth, then the cups for the second tenth and up to the half. All cups say: lab, do not drink. Right, two equal cups filled to the same height on white paper, the first drops and water, and the whole rock.")
def lab(c):
    """E4, Chapter 4, fig:fdr-lab."""
    page(c, FULL, 3.2)
    c.path([(0.15, 1.75), (0.35, 1.4), (8.35, 1.4), (8.55, 1.75)], color=LINE, width=2.4)
    words(c, 4.35, 1.05, "a tray with a rim")
    for x, name, level in ((1.65, "first tenth", 0.2), (4.35, "second tenth", 0), (7.05, "up to the half", 0)):
        cup(c, x, 1.5, 2.25, 1.6, level, share=0.12)
        words(c, x, 2.62, ["lab,", "do not drink"], line=0.38)
        if not level:
            words(c, x, 3.5, name)
    filter_with_ice(c, 1.65, 3.45, 2.3, 0.2, 7, channel=0.4)
    drop(c, 1.65, 3.1, 0.1, 0.08)
    left(c, 3.05, 7.2, "ice with salt and food colour")
    lead(c, (3.0, 7.1), (2.2, 6.2))
    left(c, 3.35, 5.3, "paper filter in its holder")
    lead(c, (3.3, 5.25), (2.55, 4.85))
    left(c, 3.35, 4.45, "below it: the cup for the first tenth")
    c.segment((8.95, 1.0), (8.95, 7.4), color=GREY, width=0.8, dash="dotted")
    rect(c, 9.25, 1.35, 13.3, 1.5, colour=GREY, width=0.8, fill="#ffffff")
    words(c, 11.27, 1.05, "white paper")
    for x, name in ((10.3, ["first drops", "and water"]), (12.3, ["whole", "rock"])):
        cup(c, x, 1.55, 1.6, 1.5, 0.75, share=0.45)
        words(c, x, 3.65, name)
    c.segment((9.55, 2.3), (13.05, 2.3), color=LINE, width=0.9, dash="dashed", layer=MARK)
    words(c, 11.27, 4.75, "the same height")
    lead(c, (11.27, 4.55), (11.27, 2.36))
    words(c, 11.27, 7.2, "the comparison")
    says(c, 13.35, 0.35, "drawn, not yet done by a person")
