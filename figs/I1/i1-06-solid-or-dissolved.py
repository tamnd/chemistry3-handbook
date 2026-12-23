"""I1, Chapter 6, Section 2: two giants and a small rest, the two roads, the sizes that match, the school table and two checks."""

from _i1_06 import (ANION, CATION, FULL, KSP, MARK, METALS, NARROW, PULL, PUSH, RADIUS, STRUT, WATER, WRONG, ball, cup, frame, hooks, page,
                    step, tint, words)

from chb.figlib import figure

CRYSTAL, LIQUID = 2634.7, 2623.2                                                      # kJ/mol for CaF2, wagman1982
FLUORIDE, SULFATE = 133, 230                                                          # pm: Chapter 2, and exr:ear-size-rule
HYDROXIDE = {"Mg": -11.2, "Ca": -5.33, "Ba": -3.6}                                    # Ba(OH)2 with eight waters; nothing for Sr in the table


@figure("i1-06-two-large-one-small", size=(FULL, 2.9), kind="energy-profile",
        alt="From a line at the top, the free ions Ca2+ and two F-, two long arrows go down. The left one, into the crystal, is 2634.7 kJ/mol long, and the right one, into "
            "the water, 2623.2. They seem to end at one height. A circle shows the ends enlarged: the crystal lies 11.5 lower than the water.")
def giants(c):
    page(c, FULL, 2.9)
    top, low = 6.35, 1.0
    k = (top - low) / CRYSTAL
    c.segment((0.6, top), (7.4, top), width=1.8)
    c.label((4.0, top), r"\mathrm{Ca^{2+}(g) + 2\,F^-(g)}", pos="above", gap=4)
    c.segment((0.6, low), (3.6, low), width=1.8)
    c.segment((4.4, top - k * LIQUID), (7.4, top - k * LIQUID), width=1.8)
    step(c, 2.1, top, low, "-2634.7", width=3.2, size="")
    step(c, 5.9, top, top - k * LIQUID, "-2623.2", width=3.2, size="")
    c.text((2.1, 0.55), STRUT + "in the crystal", size="footnotesize")
    c.text((5.9, 0.55), STRUT + "in the water", size="footnotesize")
    x, y, r = 11.2, 3.0, 2.2
    c.circle((4.0, low), 0.42, width=1.0, color=MARK)
    for p, q in (((4.08, low + 0.41), (x - 0.75, y + 2.07)), ((4.08, low - 0.41), (x - 0.75, y - 2.07))):
        c.segment(p, q, color=MARK, width=0.7)
    c.circle((x, y), r, fill="white", color=MARK, width=1.4)
    gap = 0.115 * 11.5                                                                 # cm for the rest, 60 times the scale beside it
    assert 55 < 0.115 / k < 60
    a, b = y + gap / 2, y - gap / 2
    c.segment((x - 1.75, b), (x - 0.15, b), width=1.8)
    c.segment((x + 0.15, a), (x + 1.75, a), width=1.8)
    c.segment((x - 0.15, b), (x + 1.1, b), width=0.7, color="muted", dash="dashed")
    c.arrow((x + 0.65, b), (x + 0.65, a), width=2.2, color="#C2410C")
    c.label((x + 0.65, y), "11.5", pos="right", gap=4, color="#C2410C")
    c.text((x - 0.95, b - 0.3), STRUT + "crystal", size="footnotesize")
    c.text((x + 0.95, a + 0.3), STRUT + "water", size="footnotesize")
    c.text((x, 0.4), STRUT + "nearly 60 times larger", size="footnotesize", color=MARK)
    c.text((9.0, 6.55), STRUT + "in kJ/mol", pos="right", gap=0, size="footnotesize", color="muted")


def road(c, X, Y, xs, ys, color, dash="solid"):
    c.path([(X(a), Y(b)) for a, b in zip(xs, ys, strict=True)], color=color, width=2.4, dash=dash)
    for a, b in zip(xs, ys, strict=True):
        c.circle((X(a), Y(b)), 0.1, n=24, fill=color, color="ink", width=0.6)


@figure("i1-06-two-roads-cross", size=(FULL, 3.1), kind="graph",
        alt="A graph with four metals across and the logarithm of the solubility product up. The sulfates go down: 5.0, -4.2, -6.5 and -10.0. The fluorides go up: -10.1, -9.8, "
            "-8.4 and -6.7. The two lines cross between strontium and barium.")
def roads(c):
    page(c, FULL, 3.1)
    ticks = (-12, -9, -6, -3, 0, 3, 6)
    X, Y = frame(c, 1.35, 0.95, 10.4, 7.2, (0.6, 4.4), (-12.5, 6.5), (1, 2, 3, 4), ticks, yname="solubility product, powers of ten",
                 xl=[r"\mathrm{%s}" % m for m in METALS], yl=[f"10^{{{t}}}" for t in ticks])
    for name, colour in (("sulfate", PUSH), ("fluoride", MARK)):
        road(c, X, Y, (1, 2, 3, 4), KSP[name], colour)
    for i in range(4):
        s, f = KSP["sulfate"][i], KSP["fluoride"][i]
        c.label((X(i + 1), Y(s)), f"{s:.1f}", pos="above right" if i < 3 else "below", gap=4, color=PUSH, size="footnotesize")
        c.label((X(i + 1), Y(f)), f"{f:.1f}", pos="below" if i < 3 else "above", gap=5, color=MARK, size="footnotesize")
    words(c, 10.65, Y(-9.9) + 0.2, ("sulfates", r"$\mathrm{MSO_4}$"), color=PUSH)
    words(c, 10.65, Y(-6.3) + 0.2, ("fluorides", r"$\mathrm{MF_2}$"), color=MARK)
    words(c, 10.65, 6.6, ("up: more", "dissolves"), color="muted")


@figure("i1-06-size-match", size=(FULL, 2.7), kind="drawing",
        alt="Four pairs of balls that touch, at one scale. Fluoride with a radius of 133 pm beside magnesium and beside barium: the distance of the centres is 207 and 268 pm, 30 "
            "percent more. Sulfate with 230 pm beside the same two ions: 304 and 365 pm, 20 percent more.")
def match(c):
    page(c, FULL, 2.7)
    k = 0.0074
    for x0, an, r, name, more in ((0.4, "F^-", FLUORIDE, "small anion", "30"), (6.5, r"SO_4^{2-}", SULFATE, "large anion", "20")):
        d = [r + RADIUS[m] for m in ("Mg", "Ba")]
        assert round(100 * (d[1] / d[0] - 1)) == int(more)
        for i, m in enumerate(("Mg", "Ba")):
            y = (4.95, 1.75)[i]
            u = x0 + k * SULFATE if r > 200 else x0 + 1.2
            v = u + k * d[i]
            ball(c, u, y, k * r, an, ANION)
            ball(c, v, y, k * RADIUS[m], m + "^{2+}", CATION[m], size="footnotesize" if m == "Ba" else "scriptsize")
            low = y - (1.2 if r < 200 else 1.0)
            for q in (u, v):
                c.segment((q, y - 0.38), (q, low - 0.1), color="muted", width=0.6, dash="dashed")
            c.arrow((u, low), (v, low), width=0.9, both=True)
            c.text(((u + v) / 2, low - 0.26), STRUT + f"{d[i]} pm", size="footnotesize")
        c.text((x0 + (2.0 if r < 200 else 2.4), 6.6), STRUT + name)
        x = x0 + (4.05 if r < 200 else 5.05)
        words(c, x, 3.55, ("distance", f"{more}\\,\\% longer"), color=MARK)


ROWS = (((r"salts of $\mathrm{Na^+}$ and $\mathrm{K^+}$",), "dissolve", ("one charge: both giants are smaller,", "and the freed ions gain order"), "the water"),
        ((r"nitrates, $\mathrm{NO_3^-}$",), "dissolve", ("one charge again, on the anion", ""), "the water"),
        (("sulfates of group 2",), "Mg yes, Ba no", ("large anion: the crystal hardly minds", "a larger metal, the water does"), "water, then crystal"),
        (("carbonates and", "phosphates of group 2"), "stay solid", ("two or three charges on both sides", ""), "the crystal"),
        (("fluorides and", "hydroxides of group 2"), "Mg no, Ba better", ("small anion: with a larger metal", "the crystal loses its lead"), "the crystal, less and less"))


@figure("i1-06-solubility-table-explained", size=(FULL, 3.0), kind="drawing",
        alt="A table with five rows. Salts of sodium and potassium dissolve: one charge, the water wins. Nitrates dissolve: one charge again, the water wins. Sulfates of group 2: "
            "magnesium yes, barium no, because the anion is large; first the water wins and then the crystal. Carbonates and phosphates of group 2 stay solid: many charges, the "
            "crystal wins. Fluorides and hydroxides of group 2: magnesium no, barium better; the crystal wins less and less.")
def table(c):
    page(c, FULL, 3.0)
    cols = (0.15, 3.6, 5.95, 11.05)
    for x, w in zip(cols, ("salts", "in water", "why", "who wins"), strict=True):
        c.text((x, 7.25), STRUT + w, pos="right", gap=0, color="muted", size="footnotesize")
    for i, (salts, does, why, who) in enumerate(ROWS):
        y = 6.3 - 1.36 * i
        c.segment((0.1, y + 0.68), (13.45, y + 0.68), color="light", width=0.9)
        two = [w for w in why if w]
        words(c, cols[0], y + (0.21 if len(salts) == 2 else 0), salts)
        c.text((cols[1], y), STRUT + does, pos="right", gap=0, size="footnotesize")
        words(c, cols[2], y + (0.21 if len(two) == 2 else 0), two)
        fill = {0: WATER, 1: WATER, 2: "#FFFFFF", 3: ANION, 4: tint(ANION, 0.55)}[i]
        c.rounded_rect(cols[3] - 0.05, y - 0.46, 13.45, y + 0.46, 0.1, fill=fill, color="muted", width=0.7)
        lines = {2: ("the water,", "then the crystal"), 4: ("the crystal,", "less and less")}.get(i, (who,))
        words(c, 12.25, y + (0.21 if len(lines) == 2 else 0), lines, pos="center")


@figure("i1-06-misconception-one-trend", size=(FULL, 2.6), kind="graph",
        alt="Left, marked wrong: one arrow down beside Mg, Ca, Sr and Ba, with the words less and less dissolves, for all salts. Right, marked right: a graph of the solubility "
            "products. The sulfates go down from 5.0 to -10.0, and the hydroxides go up from -11.2 over -5.3 to -3.6.")
def one_trend(c):
    w, h, mid = 2.54 * FULL, 2.54 * 2.6, 4.5
    page(c, FULL, 2.6)
    hooks(c, w, h, mid)
    for i, m in enumerate(METALS):
        ball(c, 0.95, 5.1 - 1.08 * i, 0.3 + 0.045 * i, m, CATION[m])
    c.arrow((1.85, 5.3), (1.85, 1.65), color=WRONG, width=3)
    words(c, 2.15, 4.2, ("“Down the", "group, less", "and less", "dissolves.”"))
    c.text((0.5, 0.6), STRUT + "one arrow for all salts", pos="right", gap=0, size="footnotesize", color=WRONG)
    ticks = (-12, -8, -4, 0, 4)
    X, Y = frame(c, mid + 1.35, 0.95, 11.2, 5.25, (0.6, 4.4), (-13, 6.5), (1, 2, 3, 4), ticks, xl=[r"\mathrm{%s}" % m for m in METALS], yl=[f"10^{{{t}}}" for t in ticks])
    road(c, X, Y, (1, 2, 3, 4), KSP["sulfate"], PUSH)
    road(c, X, Y, (1, 2, 4), [HYDROXIDE[m] for m in ("Mg", "Ca", "Ba")], PULL)
    words(c, 11.35, Y(-9.9) + 0.1, ("sulfates",), color=PUSH)
    words(c, 11.35, Y(-3.6) + 0.1, ("hydroxides",), color=PULL)
    words(c, 11.35, 5.1, ("solubility", "product"), color="muted")


@figure("i1-06-check-which-falls", size=(NARROW, 2.35), kind="drawing",
        alt="Four glasses with a clear liquid and two kinds of ions in each. Glass 1: Mg2+ and SO4 2-, solubility product 1.2 times ten to the 5. Glass 2: Ba2+ and SO4 2-, 1.1 times ten to "
            "the -10. Glass 3: Ca2+ and F-, 1.5 times ten to the -10. Glass 4: Ca2+ and OH-, 4.7 times ten to the -6.")
def falls(c):
    page(c, NARROW, 2.35)
    for i, (m, an, a, b) in enumerate((("Mg", r"SO_4^{2-}", 1.2, 5), ("Ba", r"SO_4^{2-}", 1.1, -10), ("Ca", "F^-", 1.5, -10), ("Ca", "OH^-", 4.7, -6))):
        x = 0.35 + 3.05 * i
        cup(c, x + 0.1, 1.35, 2.2, 3.3, 2.6, lean=0.15)
        ball(c, x + 0.75, 3.25, 0.42, m + "^{2+}", CATION[m])
        ball(c, x + 1.6, 2.2, 0.5 if i < 2 else 0.4, an, ANION, size="scriptsize" if i < 2 else "footnotesize")
        c.text((x + 1.2, 5.25), STRUT + f"glass {i + 1}")
        c.label((x + 1.2, 0.72), rf"K_\mathrm{{sp}} = {a}\times10^{{{b}}}", pos="center", size="footnotesize")
