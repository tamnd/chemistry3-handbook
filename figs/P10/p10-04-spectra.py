"""P10, Chapter 4, Sections 4.6 and 4.8: the model spectrum of soil, what one gamma line looks like in a crystal, a list of twelve lines, and a part of a spectrum for a problem."""

from _p10_04 import *

FAMILY = {"212pb": ("Pb-212", "#1D4ED8"), "214pb": ("Pb-214", "#B45309"), "208tl": ("Tl-208", "#BE123C"), "214bi": ("Bi-214", "#7C3AED"), "137cs": ("Cs-137", "#0F6868"),
          "228ac": ("Ac-228", "#64748B"), "40k": ("K-40", "#111827")}
LISTED = {239: 43.6, 295: 18.5, 352: 35.7, 583: 85.0, 609: 45.4, 662: 85.1, 911: 25.8, 969: 15.8, 1120: 14.9, 1461: 10.7, 1764: 15.3, 2615: 99.8}


@figure("p10-04-soil-spectrum", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Counts for each kiloelectronvolt from 100 to 2700, on a scale in powers of ten. The counts fall from some hundreds at the left to one or two at the right, with many sharp peaks. Seven of them have letters: A at 352, B at 511, C at 583, D at 609, E at 662, F at 911 and G at 1461.")
def soil(c):
    page(c, FULL, 3.5)
    x0, x1, y0, y1 = 1.25, 12.55, 1.25, 7.3
    low, high = math.log10(0.5), math.log10(2000)

    def at(e, n):
        return x0 + (x1 - x0) * (e - 100) / 2600, y0 + (y1 - y0) * (math.log10(max(n, 0.5)) - low) / (high - low)

    for n in (1, 10, 100, 1000):
        y = at(100, n)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, y, str(n), pos="left", gap=1.5)
    for e in range(500, 2501, 500):
        c.segment((at(e, 1)[0], y0 - 0.08), (at(e, 1)[0], y0), width=0.8)
        words(c, at(e, 1)[0], y0 - 0.32, str(e))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    rows = {int(r["keV"]): int(r["counts"]) for r in table("soil.csv")}
    assert len(rows) == 2601 and max(rows.values()) < 2000
    c.path([at(e, n) for e, n in sorted(rows.items())], color=COUNT, width=0.6)
    for r in table("soil-peaks.csv"):
        e = int(r["keV"])
        top = max(rows[e + k] for k in range(-3, 4))
        x, y = at(e, top)
        words(c, x + {"B": -0.1, "C": -0.07, "D": 0.09, "E": 0.1}.get(r["letter"], 0), y + 0.25, r["letter"])
    words(c, (x0 + x1) / 2, y0 - 0.8, "energy, in keV", colour="mutedtext")
    words(c, x0 - 0.25, y1 + 0.62, "clicks in each box of 1 keV", pos="right", colour="mutedtext")
    says(c, 12.75, 7.92, "model, simulated counts, seed 4")


@figure("p10-04-one-line-three-features", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="The computed picture of one gamma line of 661.7 keV. From zero energy on lies a broad slope that sinks a little, rises again to a sharp edge at 477 keV and stops there. After an empty stretch a narrow high peak stands at 662 keV.")
def three(c):
    page(c, FULL, 2.8)
    e0, rest = 661.657, 510.999
    a = e0 / rest
    edge = e0 * 2 * a / (1 + 2 * a)
    assert round(edge, 1) == 477.3

    def slope(t):
        s = t / e0
        return 2 + s * s / (a * a * (1 - s) ** 2) + s / (1 - s) * (s - 2 / a)

    top = slope(edge)
    at = plot(c, (1.0, 1.3, 12.4, 5.9), (0, 760), (0, 4.6), (0, 200, 400, 600), (), "energy that stays in the crystal, in keV", "clicks")
    c.path([at(0, 0), *[at(edge * k / 200, slope(edge * k / 200) / top) for k in range(201)], at(edge, 0)], closed=True, color=None, width=0, fill=tint(COUNT, 0.75), layer=FILL)
    c.path([*[at(edge * k / 200, slope(edge * k / 200) / top) for k in range(201)], at(edge, 0)], color=COUNT, width=1.8)
    peak = [(e0 + 0.1 * k, 4.4 * math.exp(-((0.1 * k) ** 2) / (2 * 3.0**2))) for k in range(-110, 111)]
    c.path([at(*p) for p in peak], color=COUNT, width=1.8)
    words(c, *at(215, 1.25), "the slope: a part of the energy flew away")
    x, y = at(edge, 1.0)
    words(c, x + 0.15, y - 0.15, ["the edge:", "477.3 keV"], pos="right", gap=0)
    x, y = at(e0, 4.1)
    words(c, x - 0.25, y, ["the peak: 661.7 keV,", "all energy stayed"], pos="left", gap=0)
    says(c, 12.75, 6.6, "computed, peak drawn wider than it is")


@figure("p10-04-list-of-lines", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A list in two columns with a coloured square for each nuclide. Left: 238.6 keV lead-212 43.6; 295.2 lead-214 18.5; 351.9 lead-214 35.7; 583.2 thallium-208 85.0; 609.3 bismuth-214 45.4; 661.7 caesium-137 85.1. Right: 911.2 actinium-228 25.8; 969.0 actinium-228 15.8; 1120.3 bismuth-214 14.9; 1460.8 potassium-40 10.7; 1764.5 bismuth-214 15.3; 2614.5 thallium-208 99.8.")
def lines_(c):
    page(c, FULL, 2.4)
    rows = sorted((float(r["keV"]), r["nuclide"], float(r["share_percent"])) for r in table("lines.csv", "gamma-lines"))
    rows = [r for r in rows if LISTED.get(round(r[0])) == round(r[2], 1) and r[1] in FAMILY]
    assert len(rows) == 12
    for b in range(2):
        x0 = 0.45 + 6.4 * b
        for x, w in ((x0 + 1.35, "keV"), (x0 + 4.0, "nuclide"), (x0 + 5.6, "per 100")):
            words(c, x, 5.55, w, pos="left", gap=0, colour="mutedtext")
        c.segment((x0, 5.25), (x0 + 5.8, 5.25), color="ink", width=0.9)
        for k, (e, n, share) in enumerate(rows[6 * b:6 * b + 6]):
            y = 4.75 - 0.78 * k
            name, colour = FAMILY[n]
            words(c, x0 + 1.35, y, f"{e:.1f}", pos="left", gap=0)
            rect(c, x0 + 2.0, y - 0.15, x0 + 2.3, y + 0.15, colour=colour, width=0.8, fill=colour, layer=FILL)
            words(c, x0 + 4.0, y, name, pos="left", gap=0)
            words(c, x0 + 5.6, y, f"{share:.1f}", pos="left", gap=0)
            c.segment((x0, y - 0.39), (x0 + 5.8, y - 0.39), color="light", width=0.6)


@figure("p10-04-problem-peaks-to-name", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Counts for each kiloelectronvolt from 560 to 840 in a model spectrum. On a low ragged ground stand three narrow peaks, near 605, 662 and 796 keV; the middle one is by far the highest.")
def moss(c):
    page(c, FULL, 2.6)
    rows = [(int(r["keV"]), int(r["counts"])) for r in table("moss.csv")]
    top = max(n for _, n in rows)
    at = plot(c, (1.3, 1.3, 12.4, 5.5), (560, 840), (0, 10 * math.ceil(top / 10)), range(560, 841, 40), (0, 50, 100, 150) if top > 140 else (0, 40, 80, 120), "energy, in keV", "clicks in each box of 1 keV")
    for e in range(560, 841, 10):
        x = at(e, 0)[0]
        c.segment((x, 1.24), (x, 1.3), width=0.6)
    pts = []
    for e, n in rows:
        pts += [at(max(e - 0.5, 560), n), at(min(e + 0.5, 840), n)]
    c.path(pts, color=COUNT, width=1.0)
    says(c, 12.75, 6.1, "simulated, seed 9")
