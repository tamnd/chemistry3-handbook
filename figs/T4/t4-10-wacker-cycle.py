"""T4, Chapter 10, fig:ole-wacker-cycle. The ring of palladium with the charge of each station, and the small ring of copper that touches it."""

from _t4_10 import COPPER, FULL, GOOD, GREY, METAL, OXY, WATER, arrow, bend, f, figure, math, page, tint, words

H = 3.55
X, Y, R = 8.6, 4.25, 2.75


@figure("t4-10-wacker-cycle", size=(FULL, H), kind="drawing",
        alt="A large ring with four stations: palladium with charge 2 plus, palladium with ethene, palladium bound to a chain with OH, and palladium with charge "
            "0. Ethene and water come in, ethanal leaves. On the last step a small ring of copper touches the large one, takes two electrons, and gives them to "
            "oxygen, which leaves as water.")
def views(c):
    page(c, FULL, H)
    for k, a in enumerate((90, 0, -90, -180)):
        lead, stop = {90: (22, 17), 0: (14, 32), -90: (36, 17), -180: (14, 27)}[a]
        bend(c, X, Y, R, a - lead, a - 90 + stop, METAL, width=1.9)
        m = math.radians(a - 47)
        c.circle((X + (R - 0.55) * math.cos(m), Y + (R - 0.55) * math.sin(m)), 0.25, n=30, fill="#ffffff", color=METAL, width=0.9)
        words(c, X + (R - 0.55) * math.cos(m), Y + (R - 0.55) * math.sin(m), str(k + 1), colour=METAL)
    stations = [(X, Y + R, [f("Pd^2+")], "+2", (0, -0.62)), (X + R, Y, [f("Pd^2+"), "and ethene"], "+2", (-1.25, 0)),
                (X, Y - R, [r"$\mathrm{Pd{-}CH_2{-}CH_2OH}$"], "+2", (0, 0.62)), (X - R, Y, [f("Pd^0")], "0", (0.85, 0))]
    for x, y, what, charge, (dx, dy) in stations:
        words(c, x, y, what)
        c.rounded_rect(x + dx - 0.32, y + dy - 0.22, x + dx + 0.32, y + dy + 0.22, 0.1, fill=tint(METAL, 0.8), color=METAL, width=0.8)
        words(c, x + dx, y + dy, charge, colour=METAL)
    arrow(c, [(12.1, 7.25), (10.95, 6.4)], colour=GOOD, width=1.4)
    words(c, 12.2, 7.55, "ethene", colour=GOOD)
    arrow(c, [(12.1, 1.35), (10.95, 2.15)], colour=WATER, width=1.4)
    words(c, 12.2, 1.0, "water", colour=WATER)
    arrow(c, [(10.0, 1.4), (10.6, 0.65)], colour=GREY)
    words(c, 10.9, 0.45, f("H^+"), colour=GREY)
    arrow(c, [(6.25, 2.15), (5.1, 1.35)], colour=GOOD, width=1.4)
    words(c, 4.35, 1.05, "ethanal", colour=GOOD)
    arrow(c, [(6.0, 2.55), (4.85, 2.25)], colour=GREY)
    words(c, 4.5, 2.2, f("H^+"), colour=GREY)
    # the ring of copper
    r = 1.2
    m = math.radians(135)
    x, y = X + (R + r + 0.06) * math.cos(m), Y + (R + r + 0.06) * math.sin(m)
    bend(c, x, y, r, 215, 385, COPPER, width=1.9)
    bend(c, x, y, r, 55, 185, COPPER, width=1.9)
    words(c, x, y, ["copper", r"takes 2 $\mathrm{e^-}$"], colour=COPPER)
    words(c, x - 1.35, y - 0.42, r"$2\,\mathrm{Cu^{2+}}$", pos="left", colour=COPPER)
    words(c, x + 1.0, y + 0.95, r"$2\,\mathrm{Cu^{+}}$", pos="right", colour=COPPER)
    arrow(c, [(2.75, y + 1.15), (x - 0.72, y + 1.02)], colour=OXY, width=1.4)
    words(c, 2.65, y + 1.15, r"$\frac{1}{2}\mathrm{O_2}$ and $2\,\mathrm{H^+}$", pos="left", colour=OXY)
    arrow(c, [(x - 1.13, y + 0.5), (2.75, y + 0.4)], colour=WATER, width=1.4)
    words(c, 2.65, y + 0.4, "water", pos="left", colour=WATER)
