"""I1, Chapter 4, opening and Section 1: where hydrogen stands, and the prices of its two ions."""

from _i1_04 import (CHI, COLOUR, DOWN, FIRST, FULL, GAIN, HYDRO, MARK, NARROW, STRUT, WRONG, card, hooks, ions, math, page, pt,
                    step, tint, words)

from chb.figlib import elements as el
from chb.figlib import figure, ptable
from chb.figlib import physics as ph


@figure("i1-04-opening-three-charts", size=(FULL, 1.77), kind="periodic-table",
        alt="Three wall charts with the periodic table. In the first the yellow box H stands over lithium in column 1. In the "
            "second it stands over fluorine in column 17, beside helium. In the third it floats by itself above the middle of the table.")
def opening(c):
    w, h = FULL, 1.77
    page(c, w, h)
    s, wide = 0.212, 4.3
    for k, (place, name) in enumerate((((1, -1), "over lithium"), ((17, -1), "over fluorine"), ((9.5, -0.9), "by itself"))):
        x0 = 0.12 + k * 4.46
        c.path([(x0 + 0.9, 3.65), (x0 + wide / 2, 4.25), (x0 + wide - 0.9, 3.65)], color="muted", width=0.8)
        c.circle((x0 + wide / 2, 4.27), 0.06, fill="ink")
        card(c, x0, 0.75, x0 + wide, 3.65, r=0.05, color="ink")
        for sym in el.SYMBOLS:
            if sym == "H":
                continue
            u, v = ptable.cell(sym)
            colour = {"Li": COLOUR["Li"], "F": COLOUR["F"]}.get(sym)
            px, py = x0 + 0.14 + s * (u - 0.5), 3.1 + s * (v + 0.5)
            c.polygon([(px, py - s / 2), (px + s, py - s / 2), (px + s, py + s / 2), (px, py + s / 2)], width=0.35, color="muted",
                      fill=tint(colour, 0.35) if colour else "#EEF1F4")
        u, v = place
        big = 0.4
        px, py = x0 + 0.14 + s * u, 3.1 + s * (v + 0.5)
        if k == 2:
            py = 3.1
        c.polygon([(px - s / 2, py - s / 2), (px + s / 2, py - s / 2), (px + s / 2, py + s / 2), (px - s / 2, py + s / 2)], width=1.2, fill="#F5C518")
        side = 1 if k == 0 else -1
        c.label((px + side * big, py + 0.18), r"\mathrm{H}", pos="center", box=(0.3, 0.3))
        c.text((x0 + wide / 2, 0.36), STRUT + name)


ROWS = (("electrons in the outermost shell", "1", "1", "7", "Li"),
        ("a plus one is possible", r"$\mathrm{H^+}$ on a partner", r"$\mathrm{Li^+}$", "no", "Li"),
        ("electrons to the next noble gas", "1", "7", "1", "F"),
        ("the element at 25 °C", r"gas, $\mathrm{H_2}$", "metal", r"gas, $\mathrm{F_2}$", "F"),
        ("salt with sodium, as the minus", r"$\mathrm{NaH}$", "none", r"$\mathrm{NaF}$", "F"),
        ("first electron out (kJ/mol)", *(f"{FIRST[s]:.1f}" for s in ("H", "Li", "F")), ""),
        ("extra electron in, gain (kJ/mol)", *(f"{GAIN[s]:.1f}" for s in ("H", "Li", "F")), ""),
        ("electronegativity", *(f"{CHI[s]:.2f}" for s in ("H", "Li", "F")), ""))


@figure("i1-04-eight-properties", size=(FULL, 2.75), kind="drawing",
        alt="A table with eight properties of hydrogen, lithium and fluorine. Hydrogen agrees with lithium in two rows: one outer "
            "electron, and a plus one is possible. It agrees with fluorine in three rows: one electron short of a noble gas, a gas of "
            "pairs, and a salt with sodium. In three rows of numbers it agrees with neither: 1312.0 beside 520.2 and 1681.0, 72.8 beside "
            "59.6 and 328.2, and 2.20 beside 0.98 and 3.98.")
def eight_properties(c):
    w, h = FULL, 2.75
    page(c, w, h)

    top, dy = 5.95, 0.71
    for x, name, colour in ((6.75, "hydrogen", HYDRO), (9.45, "lithium", tint(COLOUR["Li"], 0.75)), (11.9, "fluorine", tint(COLOUR["F"], 0.75))):
        c.rounded_rect(x - 1.18, top + 0.25, x + 1.18, top + 0.85, 0.1, fill=colour, color=None)
        c.text((x, top + 0.55), STRUT + name)
    for i, (name, a, b, f, like) in enumerate(ROWS):
        y = top - 0.15 - i * dy
        if i in (0, 2, 5):
            c.segment((0.1, y + dy / 2 - 0.02), (13.25, y + dy / 2 - 0.02), color="muted", width=0.7)
        c.text((0.15, y), STRUT + name, pos="right", gap=0, size="footnotesize")
        for x, v, s in ((6.75, a, "H"), (9.45, b, "Li"), (11.9, f, "F")):
            if s == like:
                c.rounded_rect(x - 0.95, y - 0.27, x + 0.95, y + 0.27, 0.08, fill=COLOUR[s], color=None)
            c.text((x, y), STRUT + v, size="footnotesize", color="white" if s == like else "ink")


@figure("i1-04-cost-and-gain", size=(FULL, 2.75), kind="energy-profile",
        alt="Steps from the free atom to its ions, all to one scale. Up, the price of one electron: hydrogen 1312.0, lithium 520.2, "
            "fluorine 1681.0 kJ/mol. Down, the gain for an extra electron: 72.8, 59.6 and 328.2. The step up of hydrogen is two and a half "
            "times that of lithium, and its step down is a small part of that of fluorine.")
def cost_and_gain(c):
    page(c, FULL, 2.75)
    k, y0 = 0.00268, 1.9
    c.segment((0.3, y0), (13.1, y0), color="muted", width=0.7, dash="dashed")
    for i, (s, name) in enumerate((("H", "hydrogen"), ("Li", "lithium"), ("F", "fluorine"))):
        x = 0.5 + 4.35 * i
        c.segment((x, y0), (x + 3.3, y0), width=1.8)
        c.text((x + 1.65, 0.3), STRUT + name)
        up, down = y0 + k * FIRST[s], y0 - k * GAIN[s]
        c.segment((x, up), (x + 1.5, up), width=1.8)
        c.segment((x + 1.8, down), (x + 3.3, down), width=1.8)
        step(c, x + 0.75, y0, up, f"+{FIRST[s]:.1f}", width=2.4, size="small")
        c.path([(x + 2.55, y0), (x + 2.55, down)], color=DOWN, width=2.4, arrow="->" if s == "F" else None)
        c.label((x + 0.75, up), rf"\mathrm{{{s}^+ + e^-}}", pos="above", gap=3, size="footnotesize")
        c.label((x + 2.55, down), rf"\mathrm{{{s}^-}}", pos="below", gap=3, size="footnotesize")
        c.label((x + 2.55, y0), f"-{GAIN[s]:.1f}", pos="above", gap=3, color=DOWN, size="small")


@figure("i1-04-bare-proton", size=(FULL, 2.65), kind="drawing",
        alt="Two circles and a dot, for a scale at which the proton is 1 mm wide. The hydrogen atom is a hall 63 m wide. A person of "
            "1.7 m in the hall is a tiny figure. The hydrogen ion is one grain of sand of 1 mm. The lithium ion is a ball 81 m wide, "
            "larger than the hall.")
def bare_proton(c):
    page(c, FULL, 2.65)
    assert round(52.9177 / 0.00084075, -3) == 63000 and round(63 * 68.3 / 52.9177) == 81
    k, y = 5.35 / 81, 3.75
    r = 63 * k / 2
    x = 2.4
    c.circle((x, y), r, n=90, fill=HYDRO, color="ink", width=1.0)
    low = y - 0.93 * r
    half = math.sqrt(r * r - (0.93 * r) ** 2)
    c.segment((x - half, low), (x + half, low), width=0.8)
    p = 1.7 * k
    c.segment((x + 0.4, low), (x + 0.4, low + 0.7 * p), width=1.2)
    c.circle((x + 0.4, low + 0.85 * p), 0.02, fill="ink")
    c.circle((x, y), 0.05, fill="ink")
    words(c, x, y + 0.75, ("proton: a grain,", "1 mm wide"), pos="center")
    c.text((x + 0.4, low + 0.33), STRUT + "a person", size="footnotesize")
    c.brace((x + r, 1.5), (x - r, 1.5), "63 m", math=False)
    c.label((x, 0.42), r"\mathrm{H}\text{, the atom}", pos="center")
    x = 6.35
    c.circle((x, y), 0.05, fill="ink")
    words(c, x, y + 0.75, ("only the grain", "is left"), pos="center")
    c.label((x, 0.42), r"\mathrm{H^+}", pos="center")
    x, r = 10.55, 81 * k / 2
    c.circle((x, y + 0.1), r, n=90, fill=tint(COLOUR["Li"], 0.75), color="ink", width=1.0)
    c.circle((x, y + 0.1), 0.05, fill="ink")
    words(c, x, y + 0.85, ("two electrons", "make a wide cloud"), pos="center")
    c.brace((x + r, 0.95), (x - r, 0.95), "81 m", math=False)
    c.label((x + 2.3, 0.42), r"\mathrm{Li^+}", pos="center")


@figure("i1-04-misconception-hydrogen-is-a-metal", size=(FULL, 2.45), kind="particles",
        alt="Left, marked wrong: the box H on top of the box Li, and the sentence it stands over lithium, so it does what lithium does. "
            "Right, marked right: three partners. With sodium, hydrogen is a minus ion in NaH. With carbon it shares, in CH4. In water its "
            "proton sits on a water molecule, as H3O plus.")
def not_a_metal(c):
    w, h, mid = 2.54 * FULL, 2.54 * 2.45, 4.7
    page(c, FULL, 2.45)
    hooks(c, w, h, mid)
    for i, (s, fill) in enumerate((("H", HYDRO), ("Li", tint(COLOUR["Li"], 0.75)), ("Na", tint(COLOUR["Li"], 0.75)))):
        y = 4.45 - 0.86 * i
        c.polygon([(0.5, y - 0.43), (1.36, y - 0.43), (1.36, y + 0.43), (0.5, y + 0.43)], fill=fill, width=0.9)
        c.label((0.93, y), rf"\mathrm{{{s}}}", pos="center")
    words(c, 1.65, 4.5, ("“It stands over", "lithium, so it", "does what", "lithium does.”"))
    c.text((0.5, 1.2), STRUT + "metal, conducts,", pos="right", gap=0, size="footnotesize", color=WRONG)
    c.label((0.5, 0.75), r"\text{always }\mathrm{H^+}", pos="right", gap=0, size="footnotesize", color=WRONG)
    x = mid + 0.45
    for i, (f, what, note) in enumerate((("NaH", "with sodium: a minus", "it has the extra electron"), ("CH_4", "with carbon: it shares", "no ion at all"),
                                         ("H_3O^+", "in water: on a partner", "the proton never swims bare"))):
        y = 4.55 - 1.6 * i
        c.label((x, y), rf"\mathrm{{{f}}}", pos="right", gap=0)
        if i == 0:
            ions(c, x + 2.0, y, "Na", 0.38, 1)
            ions(c, x + 2.95, y, "H", 0.55, -1)
        else:
            pt.molecule(c, (x + 2.45, y), "CH4" if i == 1 else "H3O+", r=0.4)
        words(c, x + 3.85, y + 0.22, (what, note))


def neighbours(c, box, yr, ticks, name, unit, values, note, color):
    f = ph.Frame(c, (2.5, 9.5), yr, box=box)
    order = ("Li", "Be", "B", "C", "N", "O", "F")
    f.axes("", "", "", "", xticks=range(3, 10), yticks=ticks, xticklabels=[rf"\mathrm{{{s}}}" for s in order], grid=False, over=0.15)
    c.text((box[0] - 0.75, box[3] + 0.62), STRUT + name + unit, pos="right", gap=0, size="footnotesize")
    c.path([f(2.5, values["H"]), f(9.5, values["H"])], color="#A87900", width=1.5, dash="dashed")
    c.label(f(2.62, values["H"]), rf"\mathrm{{H}}\ {note}", pos="above right", gap=2, color="#7A5800", size="footnotesize")
    pts = [f(3 + i, values[s]) for i, s in enumerate(order)]
    c.path(pts, color="muted", width=0.8)
    for i, s in enumerate(order):
        f.point(3 + i, values[s], color=color if s == "C" else "ink", r=3.2 if s == "C" else 2.2)
    return f


@figure("i1-04-carbon-is-the-neighbour-too", size=(FULL, 2.4), kind="graph",
        alt="Two graphs for the elements from lithium to fluorine, with a dashed line for hydrogen. Left, electronegativity: the line of "
            "hydrogen at 2.20 runs between boron, 2.04, and carbon, 2.55. Right, first ionization energy: the line of hydrogen at 1312.0 "
            "kJ/mol runs far above carbon, 1086.5, and beside oxygen, 1313.9.")
def carbon_too(c):
    page(c, FULL, 2.4)
    f = neighbours(c, (0.95, 0.75, 6.3, 5.1), (0, 4.5), (0, 1, 2, 3, 4), "electronegativity", "", CHI, "2.20", MARK)
    c.label(f(6, CHI["C"]), r"\mathrm{C}\ 2.55", pos="above left", gap=4, color=MARK, size="footnotesize")
    f = neighbours(c, (8.0, 0.75, 13.2, 5.1), (0, 1800), (0, 500, 1000, 1500), "first electron out", " (kJ/mol)", FIRST, "1312.0", MARK)
    c.label(f(6, FIRST["C"]), r"\mathrm{C}\ 1086.5", pos="below right", gap=4, color=MARK, size="footnotesize")


@figure("i1-04-check-argue-the-other-side", size=(NARROW, 1.75), kind="drawing",
        alt="Four cards with arguments. One: one electron in the outermost shell, like lithium. Two: its ion can have the charge plus one, "
            "like lithium. Three: a gas of pairs, like fluorine. Four: an outermost shell that is half full, like carbon.")
def other_side(c):
    page(c, NARROW, 1.75)
    cards = (("Li", "one electron in the", "outermost shell,", "like lithium"), ("Li", "its ion can have the", "charge plus one,", "like lithium"),
             ("F", "a gas of pairs,", "like fluorine", ""), ("C", "an outermost shell", "that is half full,", "like carbon"))
    for i, (s, *lines) in enumerate(cards):
        x, y = 0.1 + 6.02 * (i % 2), 2.3 - 2.15 * (i // 2)
        card(c, x, y, x + 5.85, y + 1.98)
        c.polygon([(x + 0.25, y + 0.55), (x + 1.15, y + 0.55), (x + 1.15, y + 1.45), (x + 0.25, y + 1.45)], fill=tint(COLOUR[s], 0.72), width=0.8)
        c.label((x + 0.7, y + 1.0), rf"\mathrm{{{s}}}", pos="center")
        lines = [t for t in lines if t]
        words(c, x + 1.45, y + 1.0 + 0.22 * (len(lines) - 1), lines, lead=0.44, size="small")
        c.text((x + 5.6, y + 1.65), str(i + 1), color="muted", size="footnotesize")


