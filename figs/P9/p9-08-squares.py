"""P9, Chapter 8: the figures of the second section. The square of Förster, the line from energies to acid constants, two titrations, four molecules, a square with a gap."""

from _p9_nap import (
    ACID,
    BASE,
    FINE,
    FULL,
    GREY,
    INK,
    LIGHT,
    PALE,
    UNIT,
    K,
    Plot,
    W,
    cycle,
    dot,
    figure,
    math,
    page,
    rows,
    star,
    words,
)

COLOURS = "real"

DYES = {r["dye"]: {k: float(v) for k, v in r.items() if k != "dye"} for r in rows("acids-in-light", "extract", "four-dyes.csv")}


def mean(a, g):
    """The mean of the energies of two wavelengths, in kJ/mol."""
    return (K / a + K / g) / 2


NAP = DYES["2-naphthol"]
LEFT, RIGHT = mean(NAP["acid_absorbs"], NAP["acid_glows"]), mean(NAP["base_absorbs"], NAP["base_glows"])
BOTTOM = NAP["pka"] * UNIT
TOP = BOTTOM + RIGHT - LEFT
assert (round(LEFT, 1), round(RIGHT, 1), round(BOTTOM, 1), round(TOP, 1), round(TOP / UNIT, 1)) == (348.0, 311.6, 54.2, 17.9, 3.1)


@figure("p9-08-around-the-square", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A square with four corners. Bottom left the acid HA, bottom right its base with the proton gone, at the top the two excited ones with a star. Light goes up 348 on the left and 311.6 on the right. The proton costs 54.2 at the bottom and 17.9 at the top, in kilojoules per mole. The heights are drawn to scale.")
def square(c):
    """P9, Chapter 8, fig:nap-square. The heights of the corners are to scale."""
    page(c, FULL, 2.75)
    s = 4.6 / LEFT
    cycle(c, (3.6, 0.9, 9.6, 0.9 + 4.6), ("HA", "A$^-$ + H$^+$", "HA*", "A$^-$* + H$^+$"), (f"{LEFT:.0f}", f"{RIGHT:.1f}", f"{BOTTOM:.1f}", f"{TOP:.1f}"), color=BASE, wide=2.2, moves=("in the dark", "in light"),
          lift=(s * BOTTOM, s * TOP))
    words(c, 3.42, 2.75, "light", pos="left", color=LIGHT)
    words(c, 9.78, 3.22, "light", pos="right", color=LIGHT)
    words(c, 0.1, 6.7, "kJ/mol", pos="right", color=GREY)
    words(c, W - 0.1, 6.7, "p$K_\\mathrm{a}^*$ = 17.9 / 5.708 = 3.1", pos="left", color=BASE)
    words(c, W - 0.1, 0.5, "p$K_\\mathrm{a}$ = 9.5", pos="left", color=GREY)


@figure("p9-08-energies-to-strength", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The fall of the acid constant in units against the difference of the energies of light from 0 to 50 kilojoules per mole. A straight line rises from zero to 8.8. Four measured dots: fluorescein at 10 and 0.1, 2-naphthol at 36 and 6.7, 7-hydroxycoumarin at 40 and 7.4, pyranine at 42 and 6.8.")
def strength(c):
    """P9, Chapter 8, fig:nap-energies-to-strength."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.2, 1.15, 12.6, 6.0), (0, 50), (0, 9))
    p.axes(xticks=range(0, 51, 10), yticks=(0, 2, 4, 6, 8), xlabel="light of the acid minus light of the base, kJ/mol", ylabel="p$K_\\mathrm{a}$ in the dark minus p$K_\\mathrm{a}$ in light")
    p.curve(lambda x: x / UNIT, color=ACID, width=1.8)
    want = {"2-naphthol": (36.3, 6.7), "7-hydroxycoumarin": (39.8, 7.4), "pyranine": (42.4, 6.8), "fluorescein": (10.0, 0.1)}
    for name, (x, y) in want.items():
        d = DYES[name]
        gap = mean(d["acid_absorbs"], d["acid_glows"]) - mean(d["base_absorbs"], d["base_glows"])
        fall = d["pka"] - d["pka_star"]
        assert (round(gap, 1), round(fall, 1)) == (x, y), (name, gap, fall)
        p.dots([gap], [fall], r=2.4, color=INK)
    p.show("2-naphthol", (32.0, 7.4), 36.0, 6.8, pos="left")
    p.show("7-hydroxycoumarin", (37.0, 8.5), 39.6, 7.55, pos="left")
    p.show("pyranine", (45.5, 6.1), 42.9, 6.7, pos="right")
    p.show("fluorescein", (13.5, 0.75), 10.5, 0.2, pos="right")
    p.text(12.5, 4.35, "one unit for", color=ACID, pos="center")
    p.text(12.5, 3.7, "each 5.7 kJ/mol", color=ACID, pos="center")


@figure("p9-08-two-titrations", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The share of the base against the pH from 0 to 12. A green curve in light rises through one half at 2.8. A grey curve in the dark rises through one half at 9.5. An arrow of 6.7 units joins them.")
def titrations(c):
    """P9, Chapter 8, fig:nap-two-titrations."""
    page(c, FULL, 2.4)
    p = Plot(c, (1.2, 1.15, 12.9, 5.3), (0, 12), (0, 1))
    p.axes(xticks=range(0, 13, 2), yticks=(0, 0.5, 1), xlabel="pH", ylabel="share of the base")
    a, b = NAP["pka_star"], NAP["pka"]
    assert round(b - a, 1) == 6.7
    p.curve(lambda x: 1 / (1 + 10 ** (a - x)), color=BASE, width=2.2)
    p.curve(lambda x: 1 / (1 + 10 ** (b - x)), color=GREY, width=2.2)
    c.arrow(p.at(b - 0.1, 0.5), p.at(a + 0.12, 0.5), color=INK, width=1.3)
    p.text((a + b) / 2, 0.58, "6.7 units")
    p.text(1.0, 0.72, "in light", color=BASE)
    p.text(10.9, 0.3, "in the dark", color=GREY)
    p.text(a + 0.2, 0.36, "2.8", color=BASE, pos="right")
    p.text(b - 0.25, 0.36, "9.5", color=GREY, pos="left")
    words(c, W - 0.05, 0.3, "model", pos="left", color=GREY)


@figure("p9-08-bases-get-stronger-too", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four rows on one scale of the acid constant from 0 to 14. A grey dot is the dark molecule and an orange star the excited one. 2-Naphthol goes from 9.5 to 2.8 and pyranine from 7.2 to 0.4, to the left. Fluorescein stays, 6.4 and 6.3. The quinoline goes from 4.0 to 14.1, to the right.")
def bases(c):
    """P9, Chapter 8, fig:nap-bases."""
    page(c, FULL, 2.6)
    p = Plot(c, (3.0, 1.15, 12.6, 5.6), (0, 15), (0, 4))
    p.axes(xticks=range(0, 15, 2), xlabel="p$K_\\mathrm{a}$ of the acid form", left=False)
    table = [(n, DYES[n]["pka"], DYES[n]["pka_star"]) for n in ("2-naphthol", "pyranine", "fluorescein")] + [("a quinoline", 4.0, 14.1)]
    assert [t[1:] for t in table] == [(9.5, 2.8), (7.2, 0.4), (6.4, 6.3), (4.0, 14.1)]
    for k, (name, dark, bright) in enumerate(table):
        y = 3.45 - k
        v = p.at(0, y)[1]
        c.segment((3.0, v), (12.6, v), color=PALE, width=0.8)
        words(c, 2.75, v, name, pos="left")
        x0, x1 = p.at(dark, 0)[0], p.at(bright, 0)[0]
        color = BASE if bright < dark - 1 else ACID if bright > dark + 1 else GREY
        if abs(bright - dark) > 1:
            t = 1 if x1 > x0 else -1
            c.arrow((x0 + 0.2 * t, v), (x1 - 0.25 * t, v), color=color, width=1.8)
        dot(c, x0, v, GREY, 0.17)
        star(c, x1, v, 0.2 if abs(bright - dark) > 1 else 0.16)
        far = (0, 0.36)
        words(c, x0 + (0.2 if abs(bright - dark) < 1 else 0), v + far[1], f"{dark:.1f}", color=GREY, size=FINE)
        words(c, x1 - (0.2 if abs(bright - dark) < 1 else 0), v + far[1], f"{bright:.1f}", size=FINE)
    words(c, p.at(11.3, 0)[0], p.at(0, 2.97)[1], "stronger acids", pos="right", color=BASE)
    words(c, p.at(9.2, 0)[0], p.at(0, 0.45)[1] + 0.33, "a stronger base", color=ACID)
    dot(c, 0.2, 6.25, GREY, 0.13)
    words(c, 0.45, 6.25, "in the dark", pos="right", color=GREY)
    star(c, 3.2, 6.25, 0.2)
    words(c, 3.5, 6.25, "in light", pos="right")


@figure("p9-08-check-around-the-square", size=(0.8 * FULL, 2.3), aspect="auto", kind="drawing",
        alt="A square of an invented acid in kilojoules per mole. Bottom 60, left 318, right 290, and a question mark at the top.")
def gap(c):
    """P9, Chapter 8, fig:nap-check-square. Invented; the answer is 60 + 290 - 318 = 32."""
    assert 60 + 290 - 318 == 32 and math.isclose(32 / UNIT, 5.606, abs_tol=1e-3)
    page(c, 0.8 * FULL, 2.3)
    cycle(c, (2.3, 0.8, 8.2, 5.0), ("HA", "A$^-$", "HA*", "A$^-$*"), ("318", "290", "60", "?"), moves=("in the dark", "in light"))
    words(c, 0.1, 5.55, "kJ/mol", pos="right", color=GREY)



