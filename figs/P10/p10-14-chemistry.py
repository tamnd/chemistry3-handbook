"""P10, Chapter 14: caesium and strontium by the roads of potassium and calcium."""

# names
from _p10_fal import (
    CAESIUM, CALCIUM, FILL, FULL, GREY, IODINE, LINE, MAIN, MARK, POTASSIUM, STRONTIUM, STRUT, WRONG, arrow, block, curve, figure, grid, ion, math, page, panel, plot, rect, says, shape, soft, tint,
    under, words,
)
# end

R = {"K": 138, "Cs": 167, "Ca": 100, "Sr": 118}                    # radii of the ions with six neighbours, in pm (Shannon)


@figure("p10-14-same-deposit-other-food", size=(FULL, 2.6), kind="graph",
        alt="Two cards with two columns each. Maize: leaves and stems 1, grain 0.16. Needles of cypress: without potassium 1, with potassium one eighth.")
def food(c):
    page(c, FULL, 2.6)
    grain = 6.2e-3 / 3.8e-2
    assert round(grain, 2) == 0.16
    for x, t, rows in ((0.4, "maize on black earth", (("leaves and stems", 1, "1"), ("grain", grain, "0.16"))), (7.1, "needles of cypress", (("without potassium", 1, "1"), ("with potassium", 1 / 8, "one eighth")))):
        panel(c, x, 0.7, x + 6.3, 6.3, r"\textbf{" + t + "}")
        c.segment((x + 0.5, 1.75), (x + 5.8, 1.75), width=1.0)
        for k, (w, v, s) in enumerate(rows):
            u = x + 1.75 + 2.8 * k
            rect(c, u - 0.65, 1.75, u + 0.65, 1.75 + 3.0 * v, colour=CAESIUM, width=1.2, fill=tint(CAESIUM, 0.5), layer=FILL)
            words(c, u, 1.75 + 3.0 * v + 0.3, r"\textbf{" + s + "}")
            words(c, u, 1.3, w)
    says(c, 13.4, 0.3, "measured")


@figure("p10-14-held-between-layers", size=(FULL, 2.9), kind="drawing",
        alt="Two thick layers of a mica that open to the right like a wedge. Between them potassium ions sit deep inside, then a caesium ion that touches both layers. Outside, where the wedge is wide, a calcium ion with six water molecules around it, too large to get in.")
def clay(c):
    page(c, FULL, 2.9)
    s = 0.50 / 138                                                 # cm for a pm
    up = [(0.4, 4.43), (4.4, 4.43), (6.4, 4.72), (8.7, 5.6)]
    dn = [(0.4, 3.37), (4.4, 3.37), (6.4, 3.08), (8.7, 2.2)]
    c.path(soft(up) + [(8.7, 6.6), (0.4, 6.6)], closed=True, color=GREY, width=1.2, fill=tint(GREY, 0.65), layer=FILL)
    c.path(soft(dn) + [(8.7, 1.2), (0.4, 1.2)], closed=True, color=GREY, width=1.2, fill=tint(GREY, 0.65), layer=FILL)
    words(c, 3.0, 5.6, "layer of the mica")
    words(c, 3.0, 2.2, "layer of the mica")
    for k in range(4):
        ion(c, 0.98 + 1.1 * k, 3.9, s * R["K"], "K$^{+}$", POTASSIUM)
    ion(c, 5.6, 3.9, s * R["Cs"], "Cs$^{+}$", CAESIUM)
    ion(c, 11.1, 3.9, s * R["Ca"], "", CALCIUM)
    words(c, 11.1, 3.9, "Ca$^{2+}$")
    for k in range(6):
        a = math.pi / 6 + k * math.pi / 3
        x, y = 11.1 + 0.85 * math.cos(a), 3.9 + 0.85 * math.sin(a)
        c.circle((x, y), 0.36, fill=tint("#0369A1", 0.82), color="#0369A1", width=0.9, layer=MAIN)
    words(c, 11.1, 5.6, "calcium keeps its water", colour=CALCIUM)
    words(c, 11.1, 2.15, ["too large for", "the narrow place"], colour=CALCIUM)
    words(c, 6.85, 3.9, "bare", pos="center", colour=CAESIUM)
    words(c, 5.6, 0.75, "the edge opens like a wedge", colour="mutedtext")
    says(c, 13.4, 0.3, "drawn")


@figure("p10-14-check-which-field", size=(FULL, 2.7), kind="drawing",
        alt="A table of two fields. Deposit: 10 and 10 kilobecquerel per square metre. Clay: much, little. Potassium in the soil: much, little. Slope: flat, flat. Used as: meadow, meadow.")
def field(c):
    page(c, FULL, 2.7)
    grid(c, 1.6, 6.3, (4.3, 3.0, 3.0), (("", "field A", "field B"), ("caesium-137, kBq/m$^2$", "10", "10"), ("clay in the soil", "much", "little"), ("potassium in the soil", "much", "little"), ("slope", "flat", "flat"),
                                      ("used as", "meadow", "meadow")), height=0.86)
    says(c, 13.4, 0.35, "invented")


@figure("p10-14-bone-takes-its-kind", size=(FULL, 2.9), kind="drawing",
        alt="A flat lattice of small calcium ions between phosphate groups. One of the calcium places holds a strontium ion, a little larger. Beside the lattice lies a much larger caesium ion with one charge, which fits no place.")
def bone(c):
    page(c, FULL, 2.9)
    s = 0.42 / 100
    rect(c, 0.4, 0.8, 8.6, 6.9, colour=GREY, width=1.0, fill=tint("#D6D3D1", 0.6), layer=FILL)
    for i in range(6):
        for j in range(4):
            x, y = 1.15 + 1.34 * i, 1.65 + 1.47 * j
            if (i + j) % 2:
                sr = (i, j) == (3, 2)
                name, colour = ("Sr", STRONTIUM) if sr else ("Ca", CALCIUM)
                ion(c, x, y, s * R[name], name + "$^{2+}$", colour)
            else:
                c.circle((x, y), 0.56, fill="#FFF7ED", color="#C2410C", width=0.8, layer=MAIN)
                words(c, x, y, "PO$_4^{\\,3-}$")
    ion(c, 11.0, 4.9, s * R["Cs"], "Cs$^{+}$", CAESIUM)
    words(c, 11.0, 3.75, ["one charge, 167 pm:", "no place for it"], colour=CAESIUM)
    words(c, 11.0, 2.35, ["strontium 118 pm,", "calcium 100 pm:", "the same two charges"], colour=STRONTIUM)
    words(c, 11.0, 6.45, r"\textbf{the mineral of bone}")
    says(c, 13.4, 0.3, "drawn")


def beta(q, z):
    """The shape of a beta spectrum with the end q in MeV, allowed form with a simple factor of the charge, highest point 1."""
    me = 0.51099895

    def raw(t):
        t = max(t, 1e-6)
        if t >= q:
            return 0.0
        e = t + me
        p = math.sqrt(e * e - me * me)
        eta = 2 * math.pi * z * e / 137.036 / p
        return p * e * (q - t) ** 2 * eta / (1 - math.exp(-eta))
    top = max(raw(q * k / 400) for k in range(1, 400))
    return lambda t: raw(t) / top


@figure("p10-14-hard-to-see", size=(FULL, 2.8), kind="spectrum",
        alt="Two spectra over the energy. Left: a flat, low ground and one narrow line at 662 kiloelectronvolts, named caesium-137. Right: two broad hills, one that ends at 546 and one that ends at 2280 kiloelectronvolts, without any line.")
def hard(c):
    page(c, FULL, 2.8)

    def peak(e):
        return 0.12 * (1 if e < 477 else math.exp(-((e - 477) / 40) ** 2)) + 0.95 * math.exp(-((e - 662) / 9) ** 2 / 2) + 0.02
    a = plot(c, (0.8, 1.4, 6.2, 5.8), (0, 1000), (0, 1.1), (0, 200, 400, 600, 800, 1000), [], "energy in keV", "counts")
    under(c, a, peak, 0, 1000, CAESIUM, 0.8, n=400)
    curve(c, a, peak, 0, 1000, CAESIUM, 1.6, n=500)
    words(c, a(640, 0)[0], a(0, 0.85)[1], [r"\textbf{caesium-137}", "a line at 662"], pos="left", colour=CAESIUM)
    b = plot(c, (7.6, 1.4, 13.0, 5.8), (0, 2500), (0, 1.1), (0, 500, 1000, 1500, 2000, 2500), [], "energy in keV", "counts")
    sr, y = beta(0.546, 39), beta(2.280, 40)
    f1, f2 = (lambda e: sr(e / 1000)), (lambda e: 0.33 * y(e / 1000))
    for f, colour, e in ((f2, "#0F766E", 2280), (f1, STRONTIUM, 546)):
        under(c, b, f, 0, e, colour, 0.8)
        curve(c, b, f, 0, e, colour, 1.6)
    words(c, b(560, 0)[0], b(0, 0.8)[1], [r"\textbf{strontium-90}", "ends at 546"], pos="right", colour=STRONTIUM)
    words(c, b(1450, 0)[0], b(0, 0.42)[1], [r"\textbf{yttrium-90}", "ends at 2280"], pos="right", colour="#0F766E")
    says(c, 13.4, 0.25, "model")


@figure("p10-14-check-milk-or-bone", size=(FULL, 2.2), kind="drawing",
        alt="A table with four lines. 1: milk of a goat in summer, iodine. 2: bone of a deer, strontium. 3: bone of a reindeer, caesium. 4: mushroom of the forest, caesium.")
def samples(c):
    page(c, FULL, 2.2)
    grid(c, 2.0, 5.2, (1.0, 5.4, 3.2), (("", "sample", "found in it"), (r"\textbf{1}", "milk of a goat, first summer", "iodine"), (r"\textbf{2}", "bone of a deer", "strontium"), (r"\textbf{3}", "bone of a reindeer", "caesium"),
                                        (r"\textbf{4}", "mushroom from a forest", "caesium")), height=0.86, left=(1,))
    says(c, 13.4, 0.3, "invented")
