"""M3, Chapter 10, opening and Section 1: a hand on a handle, three views of a plate of alumina, three questions to a bar, one mole of atoms, a gram or a litre."""

from _m3_10 import *

R3 = 3 * 8.314462
# J/(mol K) for one mole of atoms at 25 degrees, from the JANAF tables; the second number is the mass of a mole, the third the density in g/cm3
MOLE = (("lead", 26.836, METAL), ("sodium chloride", 50.509 / 2, CERAMIC), ("iron", 25.094, METAL), ("copper", 24.442, METAL), ("aluminium", 24.209, METAL),
        ("silicon", 20.0, CERAMIC), ("beryllium", 16.38, METAL), ("boron", 11.315, CERAMIC))
FOUR = (("magnesium", 24.869, 24.305, 1.737), ("iron", 25.094, 55.845, 7.875), ("copper", 24.442, 63.546, 8.934), ("lead", 26.836, 207.2, 11.34))
assert sum(abs(v / R3 - 1) < 0.08 for _, v, _ in MOLE) == 5


@figure("m3-10-opening-hand-on-a-handle", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Three pans of 180 degrees with handles of one shape, 15 centimetres long. The copper handle is hot along its whole length and has 156 degrees at its end, marked with a cross. The handle of stainless steel falls to 38 degrees and the one of wood to 20 degrees, and a hand holds each of them.")
def opening(c):
    page(c, FULL, 2.75)
    for name, lam, y in (("copper", 401, 5.35), ("stainless steel", 16.3, 3.3), ("wood", 0.16, 1.25)):
        red = heat(180)
        c.path([(0.45, y + 0.95), (0.7, y), (3.2, y), (3.45, y + 0.95)], closed=True, color=LINE, width=1.2, fill=tint(red, 0.25), layer=FILL)
        words(c, 1.95, y + 0.47, "180 °C")
        rod(c, 3.35, 9.35, y + 0.6, y + 0.8, lambda s, lam=lam: handle(150 * s, lam))
        words(c, 6.0, y + 1.12, name)
        end = round(handle(150, lam))
        if lam > 100:
            cross(c, 9.75, y + 0.7, r=0.2)
        else:
            hand(c, 8.75, y + 0.6)
        words(c, 13.3, y + 0.7, rf"\textbf{{{end} °C}} at the end", pos="left", gap=0, colour=WRONG if lam > 100 else RIGHT)
    c.path([(3.35, 0.62), (9.35, 0.62)], arrow="<->", color=GREY, width=0.9)
    words(c, 5.4, 0.3, "15 cm", colour="mutedtext")
    says(c, 13.35, 0.22, "computed, air of 20 °C")


@figure("m3-10-three-views-alumina-base", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a white plate with a small dark chip and gold-coloured lines on it. What you imagine: large oxide ions in rows with small aluminium ions between them, and a wave that runs through, but no free electron. What you write: the formula of alumina, 33 watts for a metre and a kelvin, a growth of 4.6 millionths for a kelvin, and no current.")
def views(c):
    page(c, FULL, 2.3)
    cut = (0.1, 4.6, 9.1, W - 0.1)
    for k, t in enumerate(("what you see", "what you imagine", "what you write")):
        panel(c, cut[k] + 0.06, 0.1, cut[k + 1] - 0.06, 5.0)
        words(c, (cut[k] + cut[k + 1]) / 2, 5.4, r"\textbf{" + t + "}")
    # the plate, in a view from above at the side
    a, b, d, e = (0.55, 2.15), (2.55, 1.15), (4.2, 2.4), (2.2, 3.5)
    c.polygon([a, b, d, e], fill="#FFFFFF", color=GREY, width=1.1)
    c.polygon([a, b, (b[0], b[1] - 0.28), (a[0], a[1] - 0.28)], fill="#E5E7EB", color=GREY, width=1.1)
    c.polygon([b, d, (d[0], d[1] - 0.28), (b[0], b[1] - 0.28)], fill="#D1D5DB", color=GREY, width=1.1)

    def on(u, v):
        return a[0] + u * (b[0] - a[0]) + v * (e[0] - a[0]), a[1] + u * (b[1] - a[1]) + v * (e[1] - a[1])

    for v in (0.3, 0.5, 0.7):
        c.path([on(0.06, v), on(0.34, v)], color="#B8860B", width=2.6)
        c.path([on(0.66, v), on(0.94, v)], color="#B8860B", width=2.6)
    c.polygon([on(0.34, 0.25), on(0.66, 0.25), on(0.66, 0.75), on(0.34, 0.75)], fill="#374151", color="ink", width=0.8)
    words(c, 2.35, 4.45, "a chip on a white plate", colour="mutedtext")
    words(c, 2.35, 0.45, "the plate is alumina", colour="mutedtext")
    # rows of ions, moved by a wave
    for j in range(4):
        for i in range(6):
            x = 5.2 + 0.66 * i + 0.09 * math.sin(2 * math.pi * i / 5) + (0.0 if j % 2 else 0.12)
            y = 1.35 + 0.72 * j
            c.circle((x, y), 0.29, fill=tint("#DC2626", 0.72), color="#B91C1C", width=0.8)
            if i < 5 and (i + j) % 3 != 2:
                c.circle((x + 0.33, y + 0.36), 0.12, fill=tint(GREY, 0.4), color=LINE, width=0.8, layer=MARK)
    words(c, 6.85, 4.45, "ions, held in place", colour="mutedtext")
    arrow(c, 5.2, 0.86, 8.5, 0.86, colour=CERAMIC)
    words(c, 6.85, 0.45, "a wave takes the heat", colour="mutedtext")
    c.text((11.2, 4.1), r"$\mathrm{Al_2O_3}$", size="Large")
    words(c, 11.2, 3.2, "33 W/(m K)")
    words(c, 11.2, 2.5, r"$4.6 \times 10^{-6}/\mathrm{K}$")
    words(c, 11.2, 1.8, "0.755 J/(g K)")
    words(c, 11.2, 0.95, "no current")


@figure("m3-10-three-questions-to-heat", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="One bar of copper and three questions. How much does it hold: one gram takes 0.385 joules for one kelvin. How well does it lead: through a cube of one metre with one kelvin between two faces go 401 watts. How much does it grow: a rod of one metre gets 16.7 micrometres longer for one kelvin.")
def questions(c):
    page(c, FULL, 2.4)
    rect(c, 4.7, 5.25, 8.75, 5.75, colour="#8A5A2B", fill=tint(COPPER, 0.25), width=1.1)
    words(c, 6.73, 5.5, "one bar of copper")
    x = (0.1, 4.55, 9.0)
    for k, (title, value, unit) in enumerate((("Hold?", "0.385", "J/(g K)"), ("Lead?", "401", "W/(m K)"), ("Grow?", "16.7", "millionths for 1 K"))):
        a, b = x[k], x[k] + 4.35
        panel(c, a, 0.1, b, 4.55)
        words(c, (a + b) / 2, 4.15, r"\textbf{" + title + "}")
        c.path([(6.73, 5.2), ((a + b) / 2, 4.6)], arrow="->", color=GREY, width=1.1)
        words(c, (a + b) / 2, 0.95, r"\textbf{" + value + "}")
        words(c, (a + b) / 2, 0.45, unit, colour="mutedtext")
    # hold: a small cube and an arrow of heat into it
    rect(c, 2.35, 2.2, 3.05, 2.9, colour="#8A5A2B", fill=tint(COPPER, 0.25))
    words(c, 2.7, 1.8, "1 g, 1 K warmer")
    arrow(c, 0.8, 2.55, 2.2, 2.55, colour=WARM, width=3)
    words(c, 1.4, 3.05, "heat")
    # lead: a slab with heat through it
    rect(c, 6.25, 2.2, 7.2, 3.4, colour="#8A5A2B", fill=tint(COPPER, 0.25))
    arrow(c, 5.0, 2.8, 8.5, 2.8, colour=WARM, width=3)
    words(c, 5.5, 3.2, "warm")
    words(c, 7.9, 3.2, "cold")
    words(c, 6.73, 1.8, "1 m thick, 1 K between")
    # grow
    rect(c, 9.5, 2.75, 12.2, 3.05, colour="#8A5A2B", fill=tint(COPPER, 0.25))
    rect(c, 12.2, 2.75, 12.65, 3.05, colour=WARM, fill="#ffffff", dash="dashed")
    c.path([(12.2, 2.5), (12.75, 2.5)], arrow="->", color=WARM, width=1.6)
    words(c, 11.2, 3.45, "gets longer")
    words(c, 11.2, 1.8, "1 m gives 16.7 µm")


@figure("m3-10-one-mole-of-atoms", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Bars for the heat capacity of one mole of atoms at 25 degrees in joules for a kelvin: lead 26.8, sodium chloride 25.3, iron 25.1, copper 24.4, aluminium 24.2, silicon 20.0, beryllium 16.4, boron 11.3. A line stands at 24.9, three times the gas constant.")
def mole(c):
    page(c, FULL, 2.55)
    x0, x1 = 3.1, 11.9

    def at(v):
        return x0 + (x1 - x0) * v / 30

    for k, (name, v, colour) in enumerate(MOLE):
        y = 5.55 - 0.54 * k
        words(c, x0 - 0.15, y, name, pos="left", gap=0)
        rect(c, x0, y - 0.18, at(v), y + 0.18, colour=colour, fill=tint(colour, 0.6), layer=FILL)
        words(c, 12.55, y, f"{v:.1f}", pos="left", gap=0)
    c.segment((at(R3), 1.4), (at(R3), 5.95), color=WRONG, width=1.6, dash="dashed", layer=MARK)
    words(c, at(R3), 6.2, "3R = 24.9", colour=WRONG)
    c.segment((x0, 1.45), (x1 + 0.1, 1.45), width=1.0)
    for v in (0, 10, 20, 30):
        c.segment((at(v), 1.37), (at(v), 1.45), width=0.8)
        words(c, at(v), 1.13, str(v))
    words(c, (x0 + x1) / 2, 0.65, "J/K for one mole of atoms", colour="mutedtext")
    says(c, 13.35, 0.22, "measured, at 25 °C")


@figure("m3-10-check-gram-or-litre", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Two groups of bars for four metals. For one gram and one kelvin: magnesium 1.02 joules, iron 0.45, copper 0.38, lead 0.13. For one cubic centimetre: magnesium 1.78, iron 3.54, copper 3.44, lead 1.47.")
def gram(c):
    page(c, FULL, 1.95)
    for x0, title, full, wide in ((2.35, "J/K for one gram", 1.2, 4.1), (8.0, "J/K for one cubic centimetre", 4.2, 4.1)):
        words(c, x0, 4.5, title, pos="right", gap=0, colour="mutedtext")
        for k, (name, cp, m, rho) in enumerate(FOUR):
            v = cp / m * (1 if x0 < 5 else rho)
            y = 3.85 - 0.72 * k
            if x0 < 5:
                words(c, x0 - 0.15, y, name, pos="left", gap=0)
            rect(c, x0, y - 0.22, x0 + wide * v / full, y + 0.22, colour=METAL, fill=tint(METAL, 0.6), layer=FILL)
            words(c, x0 + wide * v / full + 0.12, y, f"{v:.2f}", pos="right", gap=0)
        c.segment((x0, 1.3), (x0, 4.2), width=1.0)
    says(c, 13.35, 0.4, "computed from measured numbers")
