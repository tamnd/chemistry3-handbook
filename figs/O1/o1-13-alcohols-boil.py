"""O1, Chapter 13, fig:oxy-boil. Boiling points of alcohols, ethers and alkanes over their molar masses, from data/O1/boiling-o1/."""

from _o1_13 import IN, OUT, boiling, page, words

from chb.figlib import FULL, figure

H = 3.3
T = boiling()
MASS = {"C": 12.011, "H": 1.008, "O": 15.999}
weight = lambda n, oxygen: n * MASS["C"] + (2 * n + 2) * MASS["H"] + oxygen * MASS["O"]
ALCOHOLS = ["methanol", "ethanol", "propan-1-ol", "butan-1-ol", "pentan-1-ol", "hexan-1-ol", "heptan-1-ol", "octan-1-ol", "nonan-1-ol", "decan-1-ol"]
ALKANES = ["ethane", "propane", "butane", "pentane", "hexane", "heptane", "octane", "nonane", "decane", "undecane"]
ETHERS = {"methoxymethane": 2, "ethoxyethane": 4, "1-propoxypropane": 6, "1-butoxybutane": 8}
assert round(T["ethanol"] - T["propane"]) == 120 and round(T["decan-1-ol"] - T["undecane"]) == 37

X = lambda m: 1.75 + (m - 20) * 10.6 / 150
Y = lambda k: 1.0 + (k - 273.15 + 100) * 6.7 / 350


@figure("o1-13-alcohols-boil", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of the boiling point in degrees Celsius over the molar mass from 20 to 170 grams per mole. The curve of the alcohols runs from 65 "
            "degrees for methanol to 232 degrees for decan-1-ol. The curve of the alkanes runs below it from minus 89 to 195 degrees, and four ethers lie on it. "
            "The gap is marked as 120 degrees at ethanol and as 37 degrees at decan-1-ol.")
def alcohols_boil(c):
    page(c, FULL, H)
    for k in range(-100, 251, 50):
        c.segment((1.75, Y(k + 273.15)), (12.6, Y(k + 273.15)), color="light", width=0.6)
        words(c, 1.6, Y(k + 273.15), f"${k}$", pos="left")
    for m in range(20, 171, 30):
        c.segment((X(m), 1.0), (X(m), 0.9), color="ink", width=0.8)
        words(c, X(m), 0.65, f"${m}$")
    c.segment((1.75, 1.0), (12.6, 1.0), color="ink", width=0.9)
    words(c, 7.2, 0.18, "molar mass in g/mol")
    words(c, 0.9, 8.05, "boiling point in °C", pos="right")
    alc = [(X(weight(k + 1, 1)), Y(T[n])) for k, n in enumerate(ALCOHOLS)]
    alk = [(X(weight(k + 2, 0)), Y(T[n])) for k, n in enumerate(ALKANES)]
    for a, b, d in ((1, 1, "120"), (9, 9, "37")):
        x = (alc[a][0] + alk[b][0]) / 2
        c.path([(x, alk[b][1] + 0.12), (x, alc[a][1] - 0.12)], color="ink", width=1.0, arrow="<->")
        words(c, x + 0.14, alk[b][1] + 1.95 if a == 1 else (alc[a][1] + alk[b][1]) / 2 - 0.05, f"{d} degrees", pos="right")
    c.polyline(alc, color=OUT, width=1.2)
    c.polyline(alk, color="muted", width=1.2)
    for p in alc:
        c.circle(p, 0.1, fill=OUT, color="white", width=0.5)
    for x, y in alk:
        c.polygon([(x - 0.09, y - 0.09), (x + 0.09, y - 0.09), (x + 0.09, y + 0.09), (x - 0.09, y + 0.09)], fill="#6B7280", color="white", width=0.5)
    for n, k in ETHERS.items():
        x, y = X(weight(k, 1)), Y(T[n])
        c.polygon([(x, y + 0.17), (x + 0.17, y), (x, y - 0.17), (x - 0.17, y)], fill="white", color=IN, width=1.5)
    words(c, 5.6, 6.55, "alcohols", OUT)
    words(c, 7.6, 4.15, "alkanes", "mutedtext", "right")
    c.polygon([(9.35, 2.22), (9.52, 2.05), (9.35, 1.88), (9.18, 2.05)], fill="white", color=IN, width=1.5)
    words(c, 9.7, 2.05, "ethers", IN, "right")
