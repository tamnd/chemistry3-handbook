"""I1, Chapter 11, Section 11.3. The top of the list of potentials, the years, the stone and the skin."""

from _i1_11 import (BLUE, FULL, GOLD, GREY, HUE, MARK, RED, SMALL, VOLT, box, card, el, label, lines, math, page, text, tint)

from chb.figlib import figure

# volts in acid at 25 °C, from the tables of 1982
LIST = (("F", r"\mathrm{F_2 / F^-}", 2.889), ("", r"\mathrm{O_3 / O_2}", 2.075), ("", r"\mathrm{H_2O_2 / H_2O}", 1.763), ("", r"\mathrm{MnO_4^- / Mn^{2+}}", 1.512),
        ("Cl", r"\mathrm{Cl_2 / Cl^-}", 1.360), ("", r"\mathrm{O_2 / H_2O}", 1.229), ("Br", r"\mathrm{Br_2 / Br^-}", 1.077), ("I", r"\mathrm{I_2 / I^-}", 0.534))
assert all(v == VOLT[x] for x, _, v in LIST if x)


NUDGE = {1.512: 0.08, 1.360: 0.03, 1.229: -0.05, 1.077: -0.08}                             # the printed words, so that they do not touch


def axis(c, x, y0, k, low, high):
    """An upright axis in volts from low to high; the height of v is y0 + k (v - low)."""
    c.arrow((x, y0), (x, y0 + k * (high - low) + 0.35), width=0.9)
    v = math.ceil(2 * low) / 2
    while v <= high + 1e-9:
        y = y0 + k * (v - low)
        c.segment((x - 0.08, y), (x + 0.08, y), width=0.6)
        label(c, x - 0.2, y, f"{v:.1f}", "ink", "left")
        v += 0.5


@figure("i1-11-map-top-right", size=(4.77, 3.1), kind="graph",
        alt="An upright scale from 0.5 to 3 volts. Fluorine stands highest at 2.889 V. Below it are ozone at 2.075, hydrogen peroxide at 1.763, permanganate at 1.512, chlorine at 1.360, oxygen at 1.229, "
            "bromine at 1.077 and iodine at 0.534 V. Between ozone and fluorine there is nothing.")
def top_of_the_list(c):
    page(c, 4.77, 3.1)
    y0, k, low = 0.75, 2.45, 0.5
    axis(c, 1.5, y0, k, low, 3.0)
    label(c, 0.1, 7.5, "volts", "muted")
    for x, name, v in LIST:
        y = y0 + k * (v - low)
        col = HUE.get(x, "muted")
        c.segment((1.65, y), (4.4, y), color=col, width=2.0 if x else 1.2)
        z = y + NUDGE.get(v, 0)
        c.label((4.6, z), name, pos="right", gap=0, color=col if x else "ink", size=SMALL)
        label(c, 7.0, z, f"{v:.3f}", col if x else "ink")
    c.arrow((8.9, y0 + k * (2.889 - low)), (8.9, y0 + k * (0.7 - low)), color=MARK, width=1.6)
    lines(c, 9.15, 4.3, "can take electrons", "from the ions", "below", color=MARK)
    a, b = y0 + k * (2.075 - low), y0 + k * (2.889 - low)
    box(c, 1.65, a + 0.12, 4.4, b - 0.12, "none", tint(RED, 0.9), 0)
    label(c, 3.02, (a + b) / 2, "nobody here", RED, "center")


@figure("i1-11-long-road-to-fluorine", size=(FULL, 3.1), kind="story",
        alt="A line of time from 1810 to 1910. Above it: Ampère proposes the name fluorine, Davy prints it in 1813, Moissan has the gas on 26 June 1886, the Nobel Prize in 1906. Below it, "
            "those who were hurt: Davy, the brothers Knox, Louyet with his warning of 1846, who died, and Nicklès, who died.")
def long_road(c):
    page(c, FULL, 3.1)
    x = lambda year: 0.9 + (year - 1810) * 0.118
    y = 4.05
    c.arrow((0.4, y), (13.3, y), width=1.4)
    for t in range(1810, 1911, 10):
        c.segment((x(t), y - 0.08), (x(t), y + 0.08), width=0.6)
        if t % 20 == 10:
            label(c, x(t), y - 0.32, str(t), "muted", "center")
    label(c, 0.1, 7.5, "found", MARK)
    label(c, 0.1, 0.35, "hurt", RED)
    up = ((1812, 6.6, "Ampère", ("proposes a name:", "fluorine"), "right"), (1813, 5.25, "1813", ("Davy prints the name",), "right"),
          (1886, 6.6, "1886", ("Moissan has the gas",), "left"), (1906, 5.25, "1906", ("Nobel Prize",), "left"))
    for t, h, head, words, side in up:
        c.segment((x(t), y), (x(t), h + 0.2), color=MARK, width=0.8)
        c.circle((x(t), y), 0.09, color=MARK, fill=MARK)
        s = 0.15 if side == "right" else -0.15
        label(c, x(t) + s, h + 0.2, head, MARK, side)
        for i, w in enumerate(words):
            label(c, x(t) + s, h - 0.22 - 0.4 * i, w, "ink", side)
    down = ((1813, 2.75, "Davy", ("hands and eyes",)), (1836, 1.75, "the brothers Knox", ("poisoned, one of them", "ill for three years")),
            (1846, 2.75, "Louyet, 1846", ("warns the others, dies",)), (1868, 1.45, "Nicklès", ("dies",)))
    for t, h, head, words in down:
        top = 2.0 if head == "Nicklès" else y                                                  # the line stops under the words about Louyet
        c.segment((x(t), top), (x(t), h), color=RED, width=0.8, dash="dotted" if head in ("the brothers Knox", "Nicklès") else "solid")
        label(c, x(t) + 0.15, h, head, RED)
        for i, w in enumerate(words):
            label(c, x(t) + 0.15, h - 0.42 - 0.4 * i, w, "ink")


@figure("i1-11-moissan-1886", size=(5.03, 2.5), kind="drawing",
        alt="Two ladders. Left: fluoride keeps its electron at 2.889 V. The strongest substance below it, ozone, reaches only 2.075 V, and the place above fluorine is empty. Right: the voltage of a current is an "
            "arrow with no upper end. It goes past the line of 2.889 V.")
def moissan(c):
    page(c, 5.03, 2.5)
    k, y0 = 1.55, 0.85
    h = y0 + k * 2.889
    for x0, head in ((0.3, "a substance"), (6.9, "a current")):
        card(c, x0, 0.35, x0 + 5.6, 6.2, "muted", None, width=0.5)
        text(c, x0 + 2.8, 5.85, head)
        c.segment((x0 + 0.3, h), (x0 + 5.3, h), color=HUE["F"], width=1.2, dash="dashed")
        label(c, x0 + 5.3, h - 0.27, "fluoride: 2.889 V", HUE["F"], "left")
        c.segment((x0 + 0.3, y0), (x0 + 5.3, y0), color="muted", width=0.6)
    for x, name, v in ((0.95, r"\mathrm{I_2}", 0.534), (1.75, r"\mathrm{Cl_2}", 1.360), (2.55, r"\mathrm{O_3}", 2.075)):
        c.arrow((x, y0), (x, y0 + k * v), color=GREY, width=2.6)
        c.label((x, y0 + k * v + 0.27), name, pos="center", gap=0, size=SMALL)
    label(c, 0.6, h - 0.27, "nobody here", RED)
    x = 8.2
    c.arrow((x, y0), (x, 5.95 - 0.35), color=GOLD, width=4.0)
    lines(c, x + 0.4, 2.9, "as many volts", "as it needs", color=GOLD)


@figure("i1-11-smell-of-a-purple-stone", size=(4.77, 2.7), kind="drawing",
        alt="A dark violet stone is cut open. In it are small closed spaces with pairs of fluorine atoms, and dark specks of uranium with rays going out. The wall is calcium fluoride: each fluorine in "
            "it has its electron already.")
def stone(c):
    page(c, 4.77, 2.7)
    ring = [(0.6, 2.1), (1.3, 0.9), (3.3, 0.45), (5.6, 0.7), (7.2, 1.7), (7.35, 3.7), (6.5, 5.5), (4.4, 6.3), (2.1, 5.9), (0.8, 4.4)]
    c.path(ring, closed=True, color="ink", width=1.3, fill="#6B4A8F")
    c.path([(0.9 + 0.86 * (x - 0.6), 0.72 + 0.87 * (y - 0.45)) for x, y in ring], closed=True, color=None, fill="#A98BC9")
    for u, v, r in ((2.6, 4.2, 0.72), (5.3, 3.9, 0.8), (3.9, 2.05, 0.7)):
        c.circle((u, v), r, color="ink", width=0.8, fill="#F4F6E8")
        for dx, dy, a in ((-0.28, 0.2, 30), (0.25, -0.22, -40)):
            t = math.radians(a)
            for s in (-1, 1):
                el.atom(c, (u + dx + s * 0.13 * math.cos(t), v + dy + s * 0.13 * math.sin(t)), "F", 0.16, "none")
    for u, v in ((4.0, 3.55), (2.3, 2.45), (5.7, 2.35)):
        for a in range(15, 360, 45):
            t = math.radians(a)
            c.segment((u + 0.2 * math.cos(t), v + 0.2 * math.sin(t)), (u + 0.52 * math.cos(t), v + 0.52 * math.sin(t)), color="#FDE68A", width=1.1)
        c.circle((u, v), 0.15, color="ink", width=0.5, fill="#1F2937")
    for y, p, words, col in ((5.4, (5.75, 4.35), ("fluorine,", "locked in"), HUE["F"]), (3.6, (5.85, 2.45), ("speck of uranium", "and its rays"), GOLD), (1.8, (6.5, 1.9), ("calcium fluoride:", "nothing to give"), "#6D28D9")):
        c.segment((8.0, y - 0.1), p, color="ink", width=0.6)
        c.circle(p, 0.05, color="ink", fill="ink")
        lines(c, 8.15, y + 0.1, *words, color=col)


@figure("i1-11-hf-through-skin", size=(FULL, 3.0), kind="particles",
        alt="Two cuts through skin. Left, a strong acid: ions of hydrogen and chloride burn the outer skin. Right, hydrofluoric acid: whole molecules HF go through the skin, give off fluoride below, and "
            "fluoride holds calcium. Below stands what to do: rinse with water at once and call the emergency number at once, also when nothing hurts.")
def skin(c):
    page(c, FULL, 3.0)
    for x0, head in ((0.1, "a strong acid: ions"), (6.85, "hydrofluoric acid: whole molecules")):
        x1 = x0 + 6.45
        text(c, (x0 + x1) / 2, 7.3, head)
        box(c, x0, 5.0, x1, 6.9, None, tint(BLUE, 0.9), 0)
        box(c, x0, 4.0, x1, 5.0, None, "#E9C2A0", 0)
        box(c, x0, 1.55, x1, 4.0, None, "#F6D9D0", 0)
        c.segment((x0, 5.0), (x1, 5.0), color="ink", width=1.0)
        c.segment((x0, 4.0), (x1, 4.0), color="muted", width=0.6, dash="dashed")
        box(c, x0, 1.55, x1, 6.9, "ink", None, 0.8)
    label(c, 0.25, 6.6, "water", "muted")
    label(c, 0.25, 4.25, "outer skin", "#6B3410")
    label(c, 0.25, 1.85, "below: nerves, muscles, blood", "#7F1D1D")
    for i, (x, y) in enumerate(((1.0, 5.75), (1.9, 6.15), (2.6, 5.45), (3.6, 6.2), (4.3, 5.5), (5.2, 6.1), (5.9, 5.5))):
        if i % 2:
            el.atom(c, (x, y), "Cl", 0.27, charge=-1, size="footnotesize")
        else:
            el.atom(c, (x, y), "H", 0.22, charge=1, size="footnotesize")
    for x in (1.2, 3.1, 5.0):
        c.arrow((x, 5.2), (x, 4.72), color=RED, width=1.1)
        c.segment((x - 0.22, 4.68), (x + 0.22, 4.68), color=RED, width=1.6)
    for x, y in ((7.7, 6.3), (9.4, 6.4), (11.0, 5.9), (12.5, 6.3), (8.3, 5.5), (10.0, 4.5), (12.1, 4.5), (8.2, 3.45)):
        el.atom(c, (x - 0.13, y), "F", 0.24, "none")
        el.atom(c, (x + 0.16, y + 0.06), "H", 0.15, "none")
    text(c, 8.35, 6.33, "HF", HUE["F"], size=SMALL)
    for x, ya, yb in ((8.27, 5.2, 3.8), (10.0, 5.75, 4.85), (12.1, 5.9, 4.85), (10.0, 4.2, 3.35), (12.1, 4.2, 3.35)):
        c.arrow((x, ya), (x, yb), color=HUE["F"], width=1.2)
    for x in (10.0, 12.1):
        el.atom(c, (x - 0.56, 2.75), "F", 0.24, charge=-1, size="footnotesize")
        el.atom(c, (x + 0.56, 2.75), "F", 0.24, charge=-1, size="footnotesize")
        el.atom(c, (x, 2.75), "Ca", 0.3, charge=2, size="footnotesize")
    label(c, 11.05, 1.88, "fluoride holds the calcium", RED, "center")
    card(c, 0.1, 0.1, 13.3, 1.2, RED, tint(RED, 0.92), width=1.0)
    text(c, 6.7, 0.88, r"\textbf{Rinse with water at once. Call the emergency number at once,}", RED, size=SMALL)
    text(c, 6.7, 0.42, r"\textbf{also when nothing hurts.}", RED, size=SMALL)


@figure("i1-11-check-why-electricity", size=(4.77, 2.9), kind="graph",
        alt="An upright scale in volts. Three pairs have names: ozone at 2.075, hydrogen peroxide at 1.763 and oxygen at 1.229 V. Four empty boxes stand at 2.889, 1.360, 1.077 and 0.534 V.")
def why_electricity(c):
    page(c, 4.77, 2.9)
    y0, k, low = 0.6, 2.3, 0.5
    axis(c, 1.5, y0, k, low, 3.0)
    label(c, 0.1, 6.95, "volts", "muted")
    for x, name, v in LIST:
        if "Mn" in name:
            continue
        y = y0 + k * (v - low)
        z = y + {1.360: 0.12, 1.229: 0.0, 1.077: -0.12}.get(v, 0)
        c.segment((1.65, y), (5.0, y), color=GOLD if x else "ink", width=1.6)
        if x:
            card(c, 5.2, z - 0.15, 7.3, z + 0.15, GOLD, tint(GOLD, 0.9), r=0.06, width=0.9)
            text(c, 6.25, z, "?", GOLD, size=SMALL)
            label(c, 7.6, z, f"{v:.3f}", GOLD)
        else:
            c.label((5.25, z), name, pos="right", gap=0, size=SMALL)
            label(c, 7.6, z, f"{v:.3f}", "ink")
