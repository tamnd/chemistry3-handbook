"""I1, Chapter 11, Section 11.2. The electron affinity, the four ladders, the short weak bond and the small ion."""

from _i1_11 import (AFFINITY, BLUE, DOWN, FULL, HALF, HUE, INK, LAST, MARK, METAL, NAME, RED, SALT, SMALL, TAKE, UNDER, UP, X, box, card, el, frame,
                    label, level, math, np, page, step, text, tint)

from chb.figlib import figure

METAL_SUM = 609.4                                                                           # the two prices rounded together
assert abs(sum(METAL) - METAL_SUM) < 0.11
SIZE = {"Na": 98.7, "F": 133.0, "Cl": 180.3}                                                # pm, as in Chapter 2
BOND = {"F": (141.2, 158.0), "Cl": (198.8, 243.4), "Br": (228.1, 192.9), "I": (266.6, 151.2)}   # pm, kJ/mol


@figure("i1-11-affinity-surprise", size=(4.77, 2.6), kind="graph",
        alt="Five bars from zero: the energy that comes out when a single atom takes an electron, in kJ/mol. Fluorine 328, chlorine 349, bromine 325, iodine 295, astatine 233. "
            "The bar of fluorine is a little lower than the bar of chlorine.")
def affinity(c):
    page(c, 4.77, 2.6)
    f = frame(c, (0, 5), (0, 400), (1.3, 1.0, 11.5, 5.7))
    for v in (0, 100, 200, 300, 400):
        c.segment(f(0, v), f(5, v), color="muted", width=0.4 if v else 1.0, dash="dotted" if v else "solid", layer=UNDER)
        label(c, 1.15, f(0, v)[1], str(v), "ink", "left")
    for i, x in enumerate((*X, "At")):
        v = AFFINITY[x]
        (a, b), (d, _) = f(i + 0.22, 0), f(i + 0.78, 0)
        box(c, a, b, d, f(0, v)[1], HUE[x], tint(HUE[x], 0.55), 1.1)
        text(c, (a + d) / 2, f(0, v)[1] + 0.28, str(v), HUE[x])
        text(c, (a + d) / 2, 0.6, NAME[x])
    label(c, 0.1, 6.2, "kJ/mol", "muted")


def ladder(c, x, u, w, k, y0, numbers=True):
    """The four parts of the ladder of NaX, in kJ/mol; k is the length of 1 kJ/mol and y0 the height of the elements."""
    at = lambda e: y0 + k * e
    a = METAL[0] + METAL[1]
    b = a + HALF[x]
    d = b + TAKE[x]
    e = d + LAST[x]
    assert abs(e - SALT[x]) < 0.35
    level(c, u, at(0), w, width=1.0)
    level(c, u, at(a), w)
    level(c, u, at(b), w)
    level(c, u, at(d), w)
    level(c, u, at(e), w, width=2.4, color=HUE[x])
    p, q = u + 0.22 * w, u + 0.66 * w
    step(c, p, at(0) + 0.03, at(a) - 0.03, f"{METAL_SUM:.1f}" if numbers else "", math=False)
    step(c, p, at(a) + 0.02, at(b) - 0.02, width=1.6)
    step(c, q, at(b) - 0.03, at(d) + 0.03, width=1.9)
    step(c, q, at(d) - 0.03, at(e) + 0.03, width=1.9)
    if numbers:
        label(c, p - 0.02, at(b) + 0.22, f"{HALF[x]:.1f}", UP, "center")
        label(c, q + 0.08, at((b + d) / 2), f"{-TAKE[x]:.1f}", DOWN)
        label(c, q + 0.08, at(0) - 0.55, f"{-LAST[x]:.1f}", DOWN)
        label(c, u + w / 2, at(e) - 0.27, f"$-${-SALT[x]:.1f}", HUE[x], "center")


@figure("i1-11-who-pays-for-fluorine", size=(FULL, 3.45), kind="energy-profile",
        alt="Four ladders side by side on one scale. Each begins at the elements, climbs 609.4 kJ/mol to the sodium ion and the price of single atoms, falls when the atom takes the electron, and "
            "falls to the crystal. The salts end at minus 573.6 for fluoride, 411.2 for chloride, 361.1 for bromide and 287.8 for iodide.")
def who_pays(c):
    page(c, FULL, 3.45)
    k, y0 = 0.0051, 3.85
    c.segment((1.05, y0), (13.3, y0), color="muted", width=0.5, dash="dotted", layer=UNDER)
    label(c, 0.05, y0, "elements", "muted")
    for i, x in enumerate(X):
        u = 1.55 + 3.0 * i
        ladder(c, x, u, 2.3, k, y0)
        c.label((u + 1.15, 8.45), rf"\mathrm{{Na{x}}}", pos="center", gap=0, color=HUE[x])
    label(c, 0.05, 8.35, "kJ/mol", "muted")
    label(c, 6.7, 0.25, "blue: energy goes in. brown: energy comes out", "muted", "center")


@figure("i1-11-misconception-wants-most", size=(5.03, 2.55), kind="graph",
        alt="Two accounts of the lead of sodium fluoride over sodium chloride. Left, crossed out: the electron step makes the whole lead. Right, the measured parts: the atoms plus 42.7, the "
            "electron minus 20.4, the crystal plus 140.2, together 162.5 kJ/mol.")
def wants_most(c):
    page(c, 5.03, 2.55)
    k, base = 0.0245, 1.35
    text(c, 2.2, 6.0, "wrong")
    box(c, 1.4, base, 3.0, base + k * 162.5, RED, tint(RED, 0.8), 1.0, dash="dashed")
    label(c, 2.2, base - 0.35, "electron", "ink", "center")
    c.segment((1.0, base - 0.1), (3.4, base + k * 162.5 + 0.15), color=RED, width=1.4)
    c.segment((1.0, base + k * 162.5 + 0.15), (3.4, base - 0.1), color=RED, width=1.4)
    c.segment((0.6, base), (3.8, base), width=0.8)
    c.segment((4.35, 0.5), (4.35, 6.2), color="muted", width=0.5)
    text(c, 8.7, 6.0, "measured")
    c.segment((4.9, base), (12.6, base), width=0.8)
    parts = (("atoms", 0, 42.7, MARK, "+42.7"), ("electron", 42.7, 22.3, RED, "$-$20.4"), ("crystal", 22.3, 162.5, BLUE, "+140.2"), ("together", 0, 162.5, INK, "162.5"))
    last = None
    for i, (name, a, b, col, words) in enumerate(parts):
        u = 5.2 + 1.9 * i
        ya, yb = base + k * a, base + k * b
        box(c, u, min(ya, yb), u + 1.35, max(ya, yb), col, tint(col, 0.6 if col != INK else 0.8), 1.0)
        text(c, u + 0.67, max(ya, yb) + 0.25, words, col, size=SMALL)
        label(c, u + 0.67, base - 0.35, name, "ink", "center")
        if last is not None and i < 3:
            c.segment((u - 0.55, ya), (u, ya), color="muted", width=0.6, dash="dotted")
        last = yb
    label(c, 8.7, 0.4, "lead of NaF over NaCl, in kJ/mol", "muted", "center")


@figure("i1-11-short-and-weak", size=(4.77, 2.75), kind="graph",
        alt="The energy of the bond over its length for four molecules. Iodine 267 pm and 151 kJ/mol, bromine 228 and 193, chlorine 199 and 243: shorter is stronger. A dashed line goes on to about 320 "
            "kJ/mol at 141 pm. Fluorine stands far below it, at 158.")
def short_and_weak(c):
    page(c, 4.77, 2.75)
    f = frame(c, (120, 280), (0, 400), (1.3, 1.15, 11.3, 5.9))
    f.axes("", "", xticks=[120, 160, 200, 240, 280], yticks=[0, 100, 200, 300, 400])
    p = [BOND[x] for x in ("Cl", "Br", "I")]
    m, b = np.polyfit([q[0] for q in p], [q[1] for q in p], 1)
    c.segment(f(136, m * 136 + b), f(275, m * 275 + b), color="muted", width=1.0, dash="dashed")
    for x in X:
        d, e = BOND[x]
        q = f(d, e)
        c.circle(tuple(q), 0.13, color=HUE[x], fill=HUE[x])
        c.label((q[0] + (0.2 if x != "F" else -0.05), q[1] + (0.32 if x != "F" else -0.38)), rf"\mathrm{{{x}}}_2", pos="center" if x == "F" else "right", gap=0, color=HUE[x])
        label(c, q[0] + (0.8 if x != "F" else 0.3), q[1] + (0.32 if x != "F" else -0.38), f"{e:.0f}", HUE[x])
    c.arrow(f(141.2, m * 141.2 + b - 14), f(141.2, 172), color=RED, width=1.2)
    label(c, f(145, 0)[0], f(0, 250)[1], "missing", RED)
    label(c, 0.1, 6.55, "energy of the bond, kJ/mol", "muted")
    label(c, 11.5, 0.35, "distance of the centres, pm", "muted", "left")


def halogen_pair(c, x, y, s, k, r):
    """The molecule X2 with its bond along the page. k is cm for one pm, r the size of the disc in pm."""
    d = BOND[s][0] * k
    for side in (-1, 1):
        u = x + side * d / 2
        for a in (90, -90, 180):                                 # three lone pairs, away from the bond
            t = math.radians(a if side < 0 else 180 - a)
            tx, ty = math.cos(t), math.sin(t)
            if abs(a) == 90:
                tx, ty = -side * 0.12, math.copysign(0.993, ty)
            far, wide = r * k * 1.5, r * k * 0.72
            pts = []
            for q in np.linspace(0, 2 * math.pi, 50):
                v, w = far * (0.62 + 0.62 * math.cos(q)), wide * math.sin(q) * (1 + 0.25 * math.cos(q))
                pts.append((u + v * tx - w * ty, y + v * ty + w * tx))
            c.path(pts, closed=True, color=BLUE, width=0.7, fill=tint(BLUE, 0.72))
            for g in (-1, 1):
                m = far * 0.95
                c.circle((u + m * tx - g * 0.1 * ty, y + m * ty + g * 0.1 * tx), 0.045, color=BLUE, fill=BLUE)
    c.segment((x - d / 2, y), (x + d / 2, y), width=2.4)
    for side in (-1, 1):
        el.atom(c, (x + side * d / 2, y), s, 0.3 if s == "F" else 0.38, "symbol")
    return d


@figure("i1-11-lone-pairs-that-push", size=(4.77, 2.5), kind="structure",
        alt="Two molecules at one scale. In fluorine the centres are 141 pm apart, and the clouds of the lone pairs above and below the bond touch each other. In chlorine the centres are 199 pm apart, "
            "and there is a space between the clouds.")
def lone_pairs(c):
    page(c, 4.77, 2.5)
    k = 0.0125
    for x, s, r in ((2.95, "F", 62), (8.75, "Cl", 72)):
        d = halogen_pair(c, x, 3.65, s, k, r)
        y = 1.6
        c.segment((x - d / 2, y - 0.15), (x - d / 2, y + 0.15), color="muted", width=0.7)
        c.segment((x + d / 2, y - 0.15), (x + d / 2, y + 0.15), color="muted", width=0.7)
        c.segment((x - d / 2, y), (x + d / 2, y), color="muted", width=0.7)
        label(c, x, y - 0.4, f"{BOND[s][0]:.0f} pm", "ink", "center")
        label(c, x, 0.6, f"{BOND[s][1]:.0f} kJ/mol", HUE[s], "center")
        if s == "F":
            for v in (4.95, 2.35):
                c.arrow((x - 0.12, v), (x - 0.72, v), color=RED, width=1.3)
                c.arrow((x + 0.12, v), (x + 0.72, v), color=RED, width=1.3)
    label(c, 2.95, 5.85, "crowded", RED, "center")
    label(c, 8.75, 5.85, "more room", "muted", "center")


@figure("i1-11-fluoride-fits", size=(5.03, 2.7), kind="crystal",
        alt="One layer of sodium fluoride and one of sodium chloride at the same scale. The centres of a sodium ion and its neighbour are 232 pm apart in the fluoride and 282 pm in the chloride. "
            "The chloride ions are larger, so the ions of the layer lie farther apart.")
def fluoride_fits(c):
    page(c, 5.03, 2.7)
    k = 0.0054
    for x0, s, d in ((0.1, "F", 231.7), (6.15, "Cl", 282.0)):
        n = 4
        a = d * k
        for i in range(n):
            for j in range(n if s == "F" else 3):
                p = (x0 + SIZE[s] * k + i * a, 1.35 + SIZE[s] * k + j * a)
                na = (i + j) % 2 == 1
                q = "Na" if na else s
                el.atom(c, p, q, SIZE[q] * k, "symbol", charge=1 if na else -1, size="footnotesize")
        y = 1.0
        u = x0 + SIZE[s] * k
        c.segment((u, y - 0.12), (u, y + 0.12), color="muted", width=0.7)
        c.segment((u + a, y - 0.12), (u + a, y + 0.12), color="muted", width=0.7)
        c.segment((u, y), (u + a, y), color="muted", width=0.7)
        label(c, u + a / 2, 0.62, f"{d:.0f} pm", "ink", "center")
        c.label((x0 + 4.9 if s == "F" else x0 + 4.4, 0.62), rf"\mathrm{{Na{s}}}", pos="center", gap=0, color=HUE[s])


@figure("i1-11-check-two-reasons", size=(4.77, 2.35), kind="graph",
        alt="Six cards, each with two numbers, first for fluorine and then for chlorine. A, bond in the molecule 158 and 243 kJ/mol. B, electron affinity 328 and 349 kJ/mol. C, distance to sodium in the "
            "salt 232 and 282 pm. D, protons 9 and 17. E, outer electrons 7 and 7. F, top of the band 284.5 and 330 nm.")
def two_reasons(c):
    page(c, 4.77, 2.35)
    cards = (("A", "bond in the molecule", "158", "243", "kJ/mol"), ("B", "electron affinity", "328", "349", "kJ/mol"), ("C", "distance to sodium", "232", "282", "pm"),
             ("D", "protons", "9", "17", ""), ("E", "outer electrons", "7", "7", ""), ("F", "top of the band", "284.5", "330", "nm"))
    for i, (n, what, a, b, unit) in enumerate(cards):
        x, y = 0.1 + 4.02 * (i % 3), 3.1 - 2.85 * (i // 3)
        card(c, x, y, x + 3.85, y + 2.6)
        text(c, x + 0.35, y + 2.2, rf"\textbf{{{n}}}")
        label(c, x + 0.65, y + 2.2, what, "muted")
        text(c, x + 1.0, y + 1.15, a, HUE["F"])
        text(c, x + 2.75, y + 1.15, b, HUE["Cl"])
        label(c, x + 1.9, y + 0.38, unit, "muted", "center")
