"""I1, Chapter 11, the opening and Section 11.1. Four bulbs, the bands of their vapours, and the gap that moves."""

from _i1_11 import (ATOMS, BLUE, FULL, GAP, GOLD, GREY, HC, HUE, NAME, SMALL, TOP, UNDER, UP, VAPOUR, X, area, band, bulb, el, frame, label, level,
                    math, np, page, seen, strip, text, tint)

from chb.figlib import figure

COLOURS = "real"   # dark mode of the site keeps them


def pair(c, x, y, s, r, turn=0.0, d=0.8):
    """Two atoms in contact, with the middle of the bond at (x, y)."""
    a = math.radians(turn)
    u, v = d * r * math.cos(a), d * r * math.sin(a)
    el.atom(c, (x - u, y - v), s, r, "none")
    el.atom(c, (x + u, y + v), s, r, "none")


# ------------------------------------------------------------------------------------------------ the opening
@figure("i1-11-opening-four-bulbs", size=(FULL, 2.35), kind="drawing",
        alt="Four closed round glass bulbs hang in a row before a white wall. The first looks empty, the second is a pale yellow green, the third red brown, "
            "the fourth violet with a few dark crystals at the bottom. Under them stand the names fluorine, chlorine, bromine and iodine.")
def opening(c):
    page(c, FULL, 2.35)
    c.segment((0.3, 5.55), (13.2, 5.55), color="muted", width=2.2)
    for k, x in enumerate(X):
        u = 1.85 + 3.25 * k
        c.segment((u, 5.55), (u, 4.75), color="muted", width=0.8)
        bulb(c, u, 2.75, 1.32, VAPOUR[x], crystals=6 if x == "I" else 0)
        text(c, u, 0.95, NAME[x])
        c.label((u, 0.42), rf"\mathrm{{{x}}}_2", pos="center", gap=0, color="muted")


@figure("i1-11-three-views-iodine", size=(FULL, 2.4), kind="three-views",
        alt="Three pictures side by side. What you see: a closed bulb with violet vapour. What the particles do: pairs of iodine atoms fly about with much room. "
            "What the symbols say: green light with 2.36 eV lifts an electron from a filled level to an empty one.")
def views(c):
    page(c, FULL, 2.4)
    for x, words in ((1.95, "what you see"), (6.45, "what the particles do"), (11.2, "what the symbols say")):
        text(c, x, 5.75, words)
    bulb(c, 1.95, 2.85, 1.35, VAPOUR["I"], crystals=5)
    label(c, 1.95, 0.75, "closed", "muted", "center")
    c.rounded_rect(4.25, 1.15, 8.65, 5.2, 0.15, color="muted", width=0.7, fill=tint(VAPOUR["I"], 0.93))
    for x, y, a in ((5.05, 4.5, 20), (6.7, 3.95, 75), (8.0, 4.6, -30), (5.1, 2.7, -55), (6.55, 1.95, 10), (7.9, 2.75, 48)):
        pair(c, x, y, "I", 0.27, a)
    label(c, 6.45, 0.75, "pairs, far from each other", "muted", "center")
    level(c, 10.6, 1.75, 1.9, width=1.8)
    level(c, 10.6, 4.35, 1.9, width=1.8)
    for u in (11.3, 11.8):
        c.arrow((u, 1.45 if u < 11.5 else 2.1), (u, 2.1 if u < 11.5 else 1.45), color=BLUE, width=1.1)
    c.arrow((12.25, 1.85), (12.25, 4.25), color=UP, width=1.6)
    text(c, 12.4, 3.0, r"$2.36\,$eV", UP, "right", size=SMALL)
    t = np.linspace(0, 1, 60)
    c.path([(9.05 + 1.65 * v, 3.05 + 0.16 * math.sin(2 * math.pi * 4 * v)) for v in t], color="#15803D", width=1.2)
    c.arrow((10.68, 3.05), (11.05, 3.05), color="#15803D", width=1.2)
    label(c, 9.95, 3.5, "525 nm", "#15803D", "center")
    label(c, 11.55, 4.65, "empty", "ink", "center")
    label(c, 11.55, 1.12, "filled", "ink", "center")
    text(c, 11.2, 0.62, r"$\mathrm{I_2}$ + light $\rightarrow\ \mathrm{I_2^{*}}$", "muted", size=SMALL)


# ------------------------------------------------------------------------------------------------ the bands
@figure("i1-11-colours-over-gaps", size=(FULL, 3.45), kind="spectrum",
        alt="Four curves one below the other over the wavelength from 200 to 700 nanometres, each scaled to its own top. Fluorine has its top at 284.5 nm, chlorine "
            "at 330, bromine at 415 and iodine at 525. A coloured strip from 380 to 720 nm marks the light that an eye sees. Only the foot of chlorine reaches it, "
            "bromine covers the violet and the blue, and iodine covers the green.")
def colours_over_gaps(c):
    page(c, FULL, 3.45)
    x0, x1, h = 2.55, 12.6, 1.42
    base = [6.55, 4.88, 3.21, 1.54]
    f = frame(c, (200, 720), (0, 1), (x0, base[3], x1, base[3] + h))
    strip(c, f, 1.08, 1.34)
    for w in range(200, 701, 100):
        u = f(w, 0)[0]
        c.segment((u, base[3]), (u, base[0] + h), color="muted", width=0.35, dash="dotted", layer=UNDER)
        label(c, u, 0.98, str(w), "ink", "below", 2)
    label(c, x1, 0.25, "wavelength in nm", "ink", "left")
    label(c, f(290, 0)[0], 1.2, "ultraviolet", "muted", "center")
    for x, y in zip(X, base, strict=True):
        g = frame(c, (200, 720), (0, 1), (x0, y, x1, y + h))
        top = band(x, TOP[x])
        ws = np.linspace(200, 700, 251)
        v = [(w, min(band(x, w) / top, 1)) for w in ws]
        if x == "Br":
            v = [(w, s if w > 300 else 0) for w, s in v]
        see = [(w, s) for w, s in v if w >= 380]
        area(c, g, [(380, 0), *see, (700, 0)], HUE[x], 0.55)
        c.segment((x0, y), (x1, y), color="ink", width=0.7)
        c.path([g(*p) for p in v if p[0] >= {"F": 210, "Cl": 200, "Br": 300, "I": 200}[x]], color=HUE[x], width=1.5)
        bulb(c, 1.35, y + 0.6, 0.48, VAPOUR[x], neck=0.2, line=0.8)
        c.label((0.42, y + 0.6), rf"\mathrm{{{x}}}_2", pos="center", gap=0, color=HUE[x])
        words = f"{TOP[x]:g} nm, {GAP[x]:.2f} eV"
        u = g(TOP[x], 1)[0]
        label(c, u + (1.55 if x != "I" else 1.75), y + h - 0.12, words, HUE[x], "right")


def model(gap, amount=1.0, wide=0.36):
    """The colour behind a band of the shape of a bell curve over the energy, with its middle at the gap (eV)."""
    return seen(lambda w: amount * math.exp(-0.5 * ((HC / w - gap) / wide) ** 2))


@figure("i1-11-gap-slider", size=(FULL, 2.95), kind="graph",
        alt="Four rows for gaps of 4.0, 3.1, 2.6 and 2.25 eV. In each row a hill over the strip of visible light shows which light is taken, and a bulb at the end of the row "
            "shows what is left: colourless, yellow, orange and violet.")
def gap_slider(c):
    page(c, FULL, 2.95)
    x0, x1 = 2.3, 10.3
    for k, gap in enumerate((4.0, 3.1, 2.6, 2.25)):
        y = 5.55 - 1.62 * k
        f = frame(c, (250, 720), (0, 1), (x0, y, x1, y + 1.12))
        strip(c, f, y - 0.2, y)
        pts = [(w, math.exp(-0.5 * ((HC / w - gap) / 0.36) ** 2)) for w in np.linspace(250, 720, 160)]
        area(c, f, [(250, 0), *pts, (720, 0)], GREY, 0.7)
        c.path([f(*p) for p in pts], color="ink", width=1.3)
        text(c, 1.1, y + 0.4, f"{gap:.2f} eV".replace(".00", ".0").replace(".10", ".1").replace(".60", ".6"), UP)
        c.arrow((x1 + 0.25, y + 0.4), (x1 + 0.9, y + 0.4), color="muted", width=1.0)
        bulb(c, 12.05, y + 0.42, 0.55, model(gap), neck=0.16, line=0.8)
    label(c, 1.1, 7.1, "gap", "muted", "center")
    label(c, 6.3, 7.1, "light that is taken", "muted", "center")
    label(c, 12.05, 7.1, "what stays", "muted", "center")


# ------------------------------------------------------------------------------------------------ levels, liquids, astatine
@figure("i1-11-levels-of-a-halogen", size=(5.03, 2.7), kind="graph",
        alt="Four pairs of levels at one scale. The filled levels stand at one height. The empty ones are 4.36, 3.76, 2.99 and 2.36 eV above them, for fluorine, chlorine, "
            "bromine and iodine. Under each pair are the two atoms with the distance of their centres: 141, 199, 228 and 267 pm.")
def levels(c):
    page(c, 5.03, 2.7)
    k, y0 = 0.82, 2.2
    for i, (x, d) in enumerate(zip(X, (141, 199, 228, 267), strict=True)):
        u = 1.5 + 3.05 * i
        level(c, u - 0.75, y0, 1.7, width=2.0)
        level(c, u - 0.75, y0 + k * GAP[x], 1.7, width=2.0, color=HUE[x])
        for v, s in ((-0.45, 1), (-0.2, -1)):
            c.arrow((u + v, y0 - 0.22 * s), (u + v, y0 + 0.27 * s), color=BLUE, width=1.0)
        c.arrow((u + 0.45, y0 + 0.08), (u + 0.45, y0 + k * GAP[x] - 0.07), color=UP, width=1.5)
        text(c, u + 0.55, y0 + 0.5 * k * GAP[x], f"{GAP[x]:.2f}", UP, "right")
        r, a = 0.0021 * d, 0.0042 * d / 2
        el.atom(c, (u + 0.1 - a, 1.1), x, r, "symbol", size="footnotesize")
        el.atom(c, (u + 0.1 + a, 1.1), x, r, "symbol", size="footnotesize")
        label(c, u + 0.1, 0.25, f"{d} pm", "muted", "center")
    label(c, 0.05, 6.5, "energy in eV", "muted")
    label(c, 9.4, 5.6, "empty: pushes the atoms apart", "muted", "center")


@figure("i1-11-iodine-in-two-liquids", size=(5.03, 2.5), kind="particles",
        alt="Two closed tubes. Left, iodine in a liquid of carbon and hydrogen is violet: the molecule has nothing at its ends, and the step is short. Right, iodine in alcohol is "
            "brown: a lone pair of an oxygen atom leans on one end of the molecule, the empty level is pushed up, and the step is longer.")
def two_liquids(c):
    page(c, 5.03, 2.5)
    for k, (gas, words, head, col) in enumerate((("#9A5BC4", "in carbon and hydrogen", "violet", "#6D28D9"), ("#9A5A22", "in alcohol", "brown", "#8A4B12"))):
        x = 0.35 + 6.4 * k
        c.rounded_rect(x, 1.35, x + 1.0, 5.2, 0.4, color="ink", fill="white", width=1.1)
        c.rounded_rect(x + 0.05, 1.4, x + 0.95, 4.2, 0.35, color=None, fill=gas)
        c.polygon([(x + 0.1, 5.05), (x + 0.9, 5.05), (x + 0.82, 5.45), (x + 0.18, 5.45)], color="ink", fill="#B8A088", width=0.8)
        text(c, x + 0.5, 0.95, head, col)
        label(c, x + 3.0, 5.85, words, "ink", "center")
        el.atom(c, (x + 2.05, 4.3), "I", 0.42)
        el.atom(c, (x + 2.85, 4.3), "I", 0.42)
        y0, y1 = 1.6, 3.0 + 0.45 * k
        level(c, x + 1.8, y0, 1.6, width=1.8)
        level(c, x + 1.8, y1, 1.6, width=1.8)
        if k:
            level(c, x + 1.8, 3.0, 1.6, width=1.0, color="muted", dash="dashed")
        c.arrow((x + 2.6, y0 + 0.07), (x + 2.6, y1 - 0.07), color=UP, width=1.5)
        label(c, x + 3.55, y0, "filled", "muted")
        label(c, x + 3.55, y1, "empty", "muted")
        if k:
            el.atom(c, (x + 4.6, 4.3), "O", 0.3)
            c.path([(x + 3.95 + 0.38 * math.cos(t), 4.3 + 0.2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], closed=True, color=BLUE, width=0.7, fill=tint(BLUE, 0.75))
            for v in (-0.08, 0.08):
                c.circle((x + 3.95, 4.3 + v), 0.05, color=BLUE, fill=BLUE)
            c.segment((x + 4.87, 4.42), (x + 5.3, 4.65), width=1.2)
            c.segment((x + 4.87, 4.18), (x + 5.3, 3.95), width=1.2)
            el.atom(c, (x + 5.42, 4.72), "C", 0.22)
            el.atom(c, (x + 5.42, 3.88), "H", 0.17)
            label(c, x + 3.95, 5.05, "lone pair", BLUE, "center")
        else:
            label(c, x + 4.45, 4.3, "nothing near", "muted", "center")


@figure("i1-11-astatine", size=(5.03, 2.75), kind="graph",
        alt="Left, a falling curve: of a sample of astatine half is left after 8.1 hours, a quarter after 16.2 hours, an eighth after 24.3 hours. Right, the energy to take one electron from "
            "an atom over the period: 17.42, 12.97, 11.81, 10.45 and, for astatine, 9.32 eV.")
def astatine(c):
    page(c, 5.03, 2.75)
    f = frame(c, (0, 32), (0, 1), (1.2, 1.3, 5.5, 5.4))
    f.axes("", "", xticks=[0, 8.1, 16.2, 24.3], xticklabels=["0", "8.1", "16.2", "24.3"], yticks=[0, 0.25, 0.5, 1], yticklabels=["0", r"\tfrac14", r"\tfrac12", "1"])
    area(c, f, [(0, 0), *[(t, 0.5 ** (t / 8.1)) for t in np.linspace(0, 32, 60)], (32, 0)], GOLD, 0.8)
    f.curve(lambda t: 0.5 ** (t / 8.1), 0, 32, color=GOLD, width=1.7)
    for n in (1, 2, 3):
        c.circle(tuple(f(8.1 * n, 0.5 ** n)), 0.08, color=GOLD, fill=GOLD)
    label(c, 5.6, 0.5, "time in hours", "ink", "left")
    label(c, 0.5, 6.15, "part that is left", "ink")
    g = frame(c, (2, 6), (8, 18), (7.8, 1.3, 11.9, 5.4))
    g.axes("", "", xticks=[2, 3, 4, 5, 6], yticks=[8, 10, 12, 14, 16, 18])
    v = [float(ATOMS[s]["ionization_eV"]) for s in (*X, "At")]
    c.path([tuple(g(2 + i, e)) for i, e in enumerate(v)], color="muted", width=0.8, dash="dashed")
    for i, (s, e) in enumerate(zip((*X, "At"), v, strict=True)):
        c.circle(tuple(g(2 + i, e)), 0.11, color=HUE.get(s, GREY), fill=HUE.get(s, GREY))
        text(c, *(g(2 + i, e) + np.array([0.12, 0.3])), s, HUE.get(s, GREY), "center" if s != "F" else "right")
    label(c, 11.9, 0.5, "period", "ink", "left")
    label(c, 7.1, 6.15, "to take one electron, in eV", "ink")


@figure("i1-11-check-which-colour", size=(4.77, 1.95), kind="spectrum",
        alt="The band of an invented gas over the wavelength from 350 to 700 nm. Its top is at 480 nm. Under it is the strip of colours from violet to red.")
def which_colour(c):
    page(c, 4.77, 1.95)
    f = frame(c, (350, 700), (0, 1.1), (1.3, 1.45, 11.3, 4.2))
    strip(c, f, 1.15, 1.43, end=700)
    c.arrow((1.3, 1.45), (1.3, 4.6), width=0.8)
    c.segment((1.3, 1.45), (11.3, 1.45), width=0.8)
    for w in range(350, 701, 50):
        u = f(w, 0)[0]
        c.segment((u, 1.08), (u, 1.45), width=0.5)
        label(c, u, 1.02, str(w), "ink", "below", 2)
    pts = [(w, math.exp(-0.5 * ((HC / w - HC / 480) / 0.27) ** 2)) for w in np.linspace(350, 700, 150)]
    f.curve(([p[0] for p in pts], [p[1] for p in pts]), color="ink", width=1.6)
    c.segment(f(480, 0), f(480, 1), color="muted", width=0.7, dash="dashed")
    label(c, 1.45, 4.6, "light that is taken", "muted")
    label(c, 11.3, 0.2, "wavelength in nm", "ink", "left")

