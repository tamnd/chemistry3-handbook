"""Shared by the figures of T4, Chapter 3: axes, curves, panels, a flame, and the numbers of synthesis gas. The heats and the
entropies come from _t4_numbers.py, and an `assert` compares each printed number of the chapter. Gases are ideal gases, so every
curve is a model. All in centimetres, degrees Celsius and kilojoules."""

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LABEL, LINE, MAIN, MARK, MASS, RIGHT, ROUND, WRONG, arrow, cross, diamond, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words
from _t4_numbers import BURN_METHANE, constant, molar, reformer, root, standard, turning

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

METAL, WATER, NICKEL, SOOT = "#9AA3AF", "#1864AB", "#5F6B7A", "#343A40"
REFORM, SHIFT = "#B45309", "#0F6868"          # the two reactions of the chapter keep their colours in every graph


# ------------------------------------------------------------------------------------------ numbers of the chapter
def gibbs(name, celsius):
    """The standard Gibbs energy in kJ/mol as the straight line of the two numbers at 25 °C."""
    h, s, _ = standard(name)
    return h - (celsius + 273.15) * s / 1000


def outlet(celsius, bar, steam):
    """The gas after a tube at equilibrium, in moles for one mole of methane."""
    x, z, h2 = reformer(celsius, bar, steam)
    return {"CH4": 1 - x, "CO": x - z, "CO2": z, "H2": h2, "H2O": steam - x - z}


def bed(gas, celsius):
    """The same gas after a bed of shift at equilibrium at this temperature."""
    k = constant("shift", celsius)

    def miss(d):
        return (gas["CO2"] + d) * (gas["H2"] + d) - k * (gas["CO"] - d) * (gas["H2O"] - d)

    d = root(miss, -min(gas["CO2"], gas["H2"]) + 1e-12, min(gas["CO"], gas["H2O"]) - 1e-12)
    return {**gas, "CO": gas["CO"] - d, "H2O": gas["H2O"] - d, "CO2": gas["CO2"] + d, "H2": gas["H2"] + d}


def dry(gas, what):
    """The share of one gas in percent when the steam is left out."""
    return 100 * gas[what] / (sum(gas.values()) - gas["H2O"])


H_REF, H_SHIFT = standard("reforming")[0], standard("shift")[0]
H_ALL = H_REF + H_SHIFT                       # CH4 + 2 H2O to CO2 + 4 H2
H2 = molar("H2")
CO2_EQUATION = molar("CO2") / (4 * H2)
CO2_FIRE = CO2_EQUATION * H_ALL / BURN_METHANE
OXYGEN = 2 * H_REF / (BURN_METHANE + H_REF)   # mol O2 for one mol CH4 when the heats cancel: burnt a, reformed 1 - a, a = OXYGEN / 2
TUBE = outlet(850, 25, 3)
assert round(turning("reforming") - 273.15) == 687 and round(turning("shift") - 273.15) == 705
assert (round(H_REF, 1), round(H_SHIFT, 1), round(H_ALL, 1), round(BURN_METHANE, 1)) == (206.1, -41.2, 164.9, 802.3)
assert (round(CO2_EQUATION, 2), round(CO2_FIRE, 2), round(CO2_EQUATION + CO2_FIRE, 2)) == (5.46, 1.12, 6.58)
assert round(OXYGEN, 3) == 0.409
assert [round(dry(TUBE, g), 1) for g in ("CH4", "CO", "CO2", "H2")] == [5.3, 13.2, 8.4, 73.1]
assert [round(dry(bed(TUBE, t), "CO"), 1) for t in (450, 400, 350, 250, 200)] == [4.0, 2.8, 1.8, 0.5, 0.2]


# ------------------------------------------------------------------------------------------ axes, curves, panels
def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.78):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (v - ys[0]) / (ys[1] - ys[0])

    for v in yticks:
        p = at(xs[0], v)
        if grid:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    for u in xticks:
        p = at(u, ys[0])
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.55, ylabel, pos="right", colour="mutedtext")
    return at


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def curve(c, at, f, u0, u1, colour="ink", width=1.6, dash="solid", n=80, layer=MAIN):
    """The curve of f from u0 to u1."""
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def poly(c, at, pts, colour="ink", width=1.6, dash="solid", layer=MAIN):
    """A line through points that are given in numbers."""
    c.path([at(*p) for p in pts], color=colour, width=width, dash=dash, layer=layer)


def level(c, x0, x1, y, colour="ink", width=2.2, dash="solid"):
    """A height of enthalpy: a thick level stroke."""
    c.segment((x0, y), (x1, y), color=colour, width=width, dash=dash)


def flame(c, x, y, s=0.5):
    """A flame on the point (x, y)."""
    def shape(k, colour, share):
        pts = [(x + k * u, y + k * v) for u, v in ((0, 0), (-0.38, 0.22), (-0.36, 0.6), (-0.12, 0.85), (-0.02, 1.3), (0.2, 0.95), (0.38, 0.6), (0.34, 0.2))]
        c.path(pts, closed=True, color=colour, width=0.8, fill=tint(colour, share))
    shape(s, "#D9480F", 0.35)
    shape(0.55 * s, "#F59F00", 0.3)


def mark(c, x, y, colour="ink", r=0.08):
    """A computed point of a curve: a small full square. A round point is for a measured or an invented number."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


def rings(c, x0, y0, x1, y1, step=0.34, r=0.13, colour=NICKEL):
    """Rings of a catalyst in a tube, in rows that are a little out of order, drawn as an idea."""
    k, y = 0, y0 + step / 2
    while y < y1 - 0.05:
        x = x0 + step / 2 + (step / 2 if k % 2 else 0)
        while x < x1 - 0.1:
            c.circle((x, y), r, color=colour, width=0.8, fill=tint(colour, 0.6))
            c.circle((x, y), 0.4 * r, color=colour, width=0.6, fill="#ffffff")
            x += step
        k, y = k + 1, y + 0.87 * step


def furnace(c, x0, y0, x1, y1, tubes=3, fires=True):
    """A cut-away furnace with upright tubes. No size can be read from it."""
    rect(c, x0, y0, x1, y1, width=1.2, fill=tint("#B45309", 0.75), layer=BACK)
    rect(c, x0 + 0.18, y0 + 0.18, x1 - 0.18, y1 - 0.18, width=0.7, fill=tint("#F59F00", 0.85), layer=BACK)
    xs = [x0 + (x1 - x0) * (i + 1) / (tubes + 1) for i in range(tubes)]
    for x in xs:
        rect(c, x - 0.16, y0 - 0.3, x + 0.16, y1 + 0.3, width=1.0, fill=tint(METAL, 0.55))
    if fires:
        gaps = [(a + b) / 2 for a, b in zip([x0 + 0.18, *xs], [*xs, x1 - 0.18], strict=True)]
        for x in gaps:
            flame(c, x, y0 + 0.22, 0.5)
    return xs


__all__ = ["BACK", "BURN_METHANE", "CO2_EQUATION", "CO2_FIRE", "ENERGY", "FILL", "FULL", "GONE", "GREY", "H2", "H_ALL", "H_REF", "H_SHIFT", "LABEL", "LINE", "MAIN", "MARK", "MASS", "METAL", "NICKEL", "OXYGEN", "REFORM", "RIGHT", "ROUND", "SHIFT", "SOOT", "TUBE", "WATER", "WRONG", "arrow", "bed", "constant", "cross", "curve", "diamond", "dot", "dotted_box", "dry", "figure", "flame", "furnace", "gibbs", "hook", "level", "mark", "molar", "outlet", "page", "panel", "plot", "poly", "pt", "rect", "reformer", "root", "rings", "says", "standard", "stream", "tint", "tonne", "turning", "unit", "words"]
