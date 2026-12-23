"""I1, Chapter 13, Section 2: the inert pair of thallium, lead and bismuth, what it costs and what it pays."""

import math

from chb.figlib import FULL, figure, photo, tint
from chb.figlib import elements as el

from _i1_13 import DOWN, ION, LEAD, MARK, NUMBER, TIN, UP, box, cross, frame, lines, page, pans, rect, say, step, tiles, words

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-13-two-below", size=(FULL, 3.0), kind="periodic-table",
        alt="A piece of the periodic table with groups 13, 14 and 15. Aluminium, gallium and indium have a large plus 3, and gallium and indium a small plus 1. "
            "Thallium has a large plus 1 and a small plus 3. Silicon, germanium and tin have a large plus 4, lead a large plus 2 and a small plus 4. "
            "Phosphorus has a large plus 5, arsenic and antimony plus 3 and plus 5, bismuth a large plus 3 and a small plus 5.")
def two_below(c):
    page(c, FULL, 3.0)
    table = (("13", (("Al", "+3", ""), ("Ga", "+3", "+1"), ("In", "+3", "+1"), ("Tl", "+1", "+3"))),
             ("14", (("Si", "+4", ""), ("Ge", "+4", "+2"), ("Sn", "+4", "+2"), ("Pb", "+2", "+4"))),
             ("15", (("P", "+5", "+3"), ("As", "+3, +5", ""), ("Sb", "+3, +5", ""), ("Bi", "+3", "+5"))))
    w, h = 3.55, 1.62
    for i, (group, column) in enumerate(table):
        x = 1.0 + i * (w + 0.12)
        words(c, x + w / 2, 7.3, f"group {group}")
        for j, (s, big, small) in enumerate(column):
            y = 6.95 - (j + 1) * (h + 0.06)
            last = j == 3
            rect(c, x, y, x + w, y + h, fill=tint(MARK, 0.82) if last else "#F4F6F8", color=MARK if last else "muted", width=1.6 if last else 0.6)
            el.atom(c, (x + 0.72, y + h / 2), s, r=0.5, size="small")
            c.label((x + (2.45 if "," in big else 2.05), y + h / 2), rf"\mathbf{{{big.replace(', +', ',~+')}}}", pos="center", gap=0, size="large", color=MARK if last else "ink")
            if small:
                c.label((x + 3.05, y + h / 2 - 0.05), small, pos="center", gap=0, size="footnotesize", color="muted")
    for j, row in enumerate(("3", "4", "5", "6")):
        words(c, 0.45, 6.95 - (j + 0.5) * (h + 0.06), f"row {row}")
    c.arrow((12.55, 6.6), (12.55, 0.5), color=MARK, width=1.8)
    words(c, 12.95, 3.6, "−2", color=MARK)


# ------------------------------------------------------------------------------------------------------- levels
@figure("i1-13-tin-or-lead", size=(FULL, 2.9), kind="energy-profile",
        alt="Two ladders of energy side by side, for tin and for lead. Both start with the dichloride and Cl2. A blue step goes up by 243 to two chlorine "
            "atoms. Then a brown step goes down: by 430 for tin, so the end lies 186 below the start, and by 213 for lead, so the end lies 30 above the start.")
def tin_or_lead(c):
    page(c, FULL, 2.9)
    k = 0.0105
    zero = 3.35
    for x, m, pays, end, colour in ((0.1, "Sn", 430, -186, TIN), (6.95, "Pb", 213, 30, LEAD)):
        up, down = NUMBER["Cl-Cl"], NUMBER[f"{m}Cl2 takes 2 Cl"]
        c.segment((x, zero), (x + 6.35, zero), color="muted", width=0.7, dash="dashed")
        top, low = zero + k * up, zero + k * (up - down)
        rect(c, x, zero - 0.035, x + 1.95, zero + 0.035, fill="ink")
        rect(c, x + 2.1, top - 0.035, x + 4.05, top + 0.035, fill="ink")
        rect(c, x + 4.2, low - 0.06, x + 6.3, low + 0.06, fill=colour)
        c.label((x + 0.97, zero), rf"\mathrm{{{m}Cl_2 + Cl_2}}", pos="below", gap=4, size="footnotesize")
        c.label((x + 3.07, top), rf"\mathrm{{{m}Cl_2 + 2\,Cl}}", pos="above", gap=4, size="footnotesize")
        c.label((x + 5.25, low), rf"\mathrm{{{m}Cl_4}}", pos="below" if m == "Sn" else "above", gap=5, size="small")
        step(c, x + 2.35, zero, top, say(up, 243), "right", 2.4)
        step(c, x + 4.5 if m == "Sn" else x + 4.0, top, low, say(down, pays), "right" if m == "Sn" else "left", 2.4)
        if m == "Sn":
            c.arrow((x + 6.1, zero), (x + 6.1, low + 0.06), width=1.0, both=True)
            c.label((x + 6.05, (zero + low) / 2 + 0.1), say(-(up - down), 186), pos="left", gap=3, size="footnotesize")
        else:
            c.label((x + 6.3, zero), say(up - down, 30) + r"\text{ too high}", pos="below left", gap=4, size="footnotesize")
        words(c, x + 3.1, 0.35, "tin" if m == "Sn" else "lead")
        assert abs(up - down - end) < 0.8
    words(c, 0.1, 7.05, "heat, kJ for one mole", "right")


# --------------------------------------------------------------------------------------------- what the electrons cost
@figure("i1-13-ionization-is-not-all", size=(FULL, 2.6), kind="graph",
        alt="Three graphs with their own scales, in kJ/mol. Group 13, the second and third electron: aluminium 4561, gallium 4944, indium 4527, thallium 4851. "
            "Group 14, the third and fourth electron: silicon 7587, germanium 7697, tin 6874, lead 7166. Group 15, the fourth and fifth electron: arsenic 10895, "
            "antimony 9533, bismuth 9670; the point of antimony is an open circle. Each line goes up and down.")
def not_all(c):
    page(c, FULL, 2.6)
    w = 4.3
    groups = (("group 13", "second and third", ("Al", "Ga", "In", "Tl"), slice(1, 3), (4561, 4944, 4527, 4851)),
              ("group 14", "third and fourth", ("Si", "Ge", "Sn", "Pb"), slice(2, 4), (7587, 7697, 6874, 7166)),
              ("group 15", "fourth and fifth", ("As", "Sb", "Bi"), slice(3, 5), (10895, 9533, 9670)))
    for i, (name, which, row, part, printed) in enumerate(groups):
        x = 0.04 + i * (w + 0.24)
        box(c, x, 0.05, x + w, 6.5)
        words(c, x + w / 2, 6.1, name)
        words(c, x + w / 2, 5.62, which + " electron", color="muted")
        v = [sum(ION[s][part]) for s in row]
        low, high = min(v), max(v)
        dx = 1.03 if len(row) == 4 else 1.35
        at = [(x + w / 2 + dx * (j - (len(row) - 1) / 2), 1.6 + 2.75 * (q - low) / (high - low)) for j, q in enumerate(v)]
        c.path(at, color=UP, width=1.8)
        for j, (p, s) in enumerate(zip(at, row, strict=True)):
            c.circle(p, 0.12, fill="white" if s == "Sb" else UP, color=UP if s == "Sb" else "ink", width=1.6 if s == "Sb" else 0.9)
            lower = any(at[n][1] > p[1] for n in (j - 1, j + 1) if 0 <= n < len(at))
            c.label(p, say(v[j], printed[j]), pos="below" if lower else "above", gap=6, size="footnotesize")
            words(c, p[0], 0.4, s, color=MARK if s in ("Tl", "Pb", "Bi") else "ink")


@figure("i1-13-weaker-bonds-below", size=(0.9 * FULL, 2.2), kind="graph",
        alt="A bar chart of the mean energy of one bond to chlorine in kJ/mol: silicon 407, germanium 349, tin 325, lead 253.")
def weaker(c):
    page(c, 0.9 * FULL, 2.2)
    f = frame(c, (0, 4), (0, 500), (1.2, 0.7, 11.9, 4.75), yticks=(0, 100, 200, 300, 400), name=r"\text{one bond, kJ/mol}")
    for n, (s, v) in enumerate((("Si", 407), ("Ge", 349), ("Sn", 325), ("Pb", 253))):
        e = NUMBER[f"{s}-Cl mean"]
        rect(c, *f(n + 0.2, 0), *f(n + 0.8, e), fill=tint(DOWN, 0.25 if s != "Pb" else 0))
        c.label(f(n + 0.5, e), say(e, v), pos="above", gap=3, size="footnotesize")
        c.label((f(n + 0.5, 0)[0], 0.33), rf"\mathrm{{{s}{{-}}Cl}}", pos="center", gap=0, size="footnotesize")


# ---------------------------------------------------------------------------------------------------- the wrong picture
def lock(c, x, y, s):
    """A closed padlock with its body s wide, the middle at (x, y)."""
    arch = [(x + 0.32 * s * math.cos(math.radians(a)), y + 0.72 * s + 0.32 * s * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    c.path([(x + 0.32 * s, y + 0.35 * s), *arch, (x - 0.32 * s, y + 0.35 * s)], color="muted", width=3.4)
    rect(c, x - 0.5 * s, y - 0.4 * s, x + 0.5 * s, y + 0.4 * s, fill="#E3E6EA")


@figure("i1-13-misconception-pair-inert", size=(FULL, 2.4), kind="drawing",
        alt="Two fields. Left, crossed out: two electrons on a closed padlock, with the words locked away for good. Right: a balance for lead. On the left pan, which is "
            "lower, the price of the two electrons, on the right pan what two bonds to chlorine pay.")
def pair_inert(c):
    page(c, FULL, 2.4)
    box(c, 0.04, 0.05, 5.2, 6.0)
    lock(c, 2.62, 2.9, 2.3)
    for d in (-0.3, 0.3):
        c.circle((2.62 + d, 2.95), 0.2, fill=MARK, width=0.8)
    words(c, 2.62, 1.2, "“a full subshell,")
    words(c, 2.62, 0.75, "locked away for good”")
    cross(c, 0.6, 1.65, 4.65, 5.7)
    box(c, 5.45, 0.05, 13.42, 6.0, color=MARK, width=1.4)
    words(c, 9.43, 5.6, "lead: a balance")
    a, b = pans(c, 9.43, 4.45, 9, arm=2.35)
    for d in (-0.3, 0.3):
        c.circle((a[0] + d, a[1] + 0.24), 0.2, fill=MARK, width=0.8)
    for d in (-0.35, 0.35):
        c.segment((b[0] + d - 0.2, b[1] + 0.22), (b[0] + d + 0.2, b[1] + 0.22), color=DOWN, width=4)
    lines(c, a[0] + 0.05, a[1] - 0.4, ("the price of", "two electrons"))
    lines(c, b[0] - 0.05, b[1] - 0.4, ("what two", "bonds pay"))
    lines(c, 9.43, 0.85, ("For lead the price is higher.",))
    words(c, 9.43, 0.42, "For tin the bonds pay more.")


# --------------------------------------------------------------------------------------------------------- photographs
@figure("i1-13-red-lead-and-white-lead", size=(FULL, 2.2), kind="photograph",
        alt="Two photographs. Left, a heap of a bright orange-red powder on a white ground. Right, the face of a young woman from a painting, with a blue scarf round "
            "her head, light skin and red lips, on a dark ground.")
def pigments(c):
    page(c, FULL, 2.2)
    xs, low = tiles(c, [photo.read("photos/red-lead"), photo.read("photos/vermeer-girl-face")], 0.04, 5.55, width=6.55)
    words(c, xs[0], low - 0.3, "red lead")
    words(c, xs[1], low - 0.3, "lead white, about 1665")


@figure("i1-13-bismuth-crystal", size=(0.95 * FULL, 2.1), kind="photograph",
        alt="Two photographs. Left, a crystal of bismuth made of many small steps with square corners, which shine in blue, green, gold and violet. Right, a heap of a white powder "
            "on a dark ground.")
def bismuth(c):
    page(c, 0.95 * FULL, 2.1)
    xs, low = tiles(c, [photo.read("photos/bismuth-crystal-oxide"), photo.read("photos/bismuth-subsalicylate")], 0.04, 5.3, width=6.2)
    words(c, xs[0], low - 0.3, "the metal")
    words(c, xs[1], low - 0.3, "a compound of the medicine")


@figure("i1-13-check-which-oxide", size=(0.85 * FULL, 1.75), kind="graph",
        alt="Four horizontal bars in kJ/mol. Silicon dioxide 811, germanium dioxide 339, tin dioxide 295, lead dioxide 58.")
def which_oxide(c):
    page(c, 0.85 * FULL, 1.75)
    for n, (s, v) in enumerate((("Si", 811), ("Ge", 339), ("Sn", 295), ("Pb", 58))):
        y, e = 3.75 - 0.95 * n, NUMBER[f"{s}O2 loses O"]
        c.label((1.25, y), rf"\mathrm{{{s}O_2}}", pos="left", gap=0)
        rect(c, 1.5, y - 0.3, 1.5 + 0.0098 * e, y + 0.3, fill=tint(UP, 0.3))
        c.label((1.5 + 0.0098 * e, y), say(e, v) + r"\ \mathrm{kJ}", pos="right", gap=5, size="footnotesize")
    c.segment((1.5, 0.4), (1.5, 4.25), width=1.0)
