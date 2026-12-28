"""I3, Chapter 14: open questions, the map of the volume, and the last pages. fig:cbl-abundance, fig:cbl-open-questions, fig:cbl-map,
fig:cbl-check-four, fig:cbl-summary, fig:cbl-wall, fig:cbl-which-ending, fig:cbl-tungsten-pairs."""

import math

from _i3 import CARBON, EMPTY, METAL, NITROGEN, SHORE, bold, ce, flight, page, panel, say
from _i3_14 import HOT, card, cobalt, field

from chb.figlib import FULL, figure, tint

# kilograms in one kilogram of the crust, wikipediaabundances2026
CRUST = {"Ti": 5.65e-3, "Mn": 9.5e-4, "Fe": 5.63e-2, "Co": 2.5e-5, "Ni": 8.4e-5, "Cu": 6.0e-5, "Zr": 1.65e-4, "Mo": 1.2e-6, "Ru": 1e-9, "Rh": 1e-9, "Pd": 1.5e-8, "W": 1.25e-6, "Re": 7e-10, "Os": 1.5e-9,
         "Ir": 1e-9, "Pt": 5e-9}
SECOND = {"Ru": 1e-10, "Rh": 1e-10}                                     # the other list of the same page
PERIOD = (("the first row", "#B45309", ("Ti", "Mn", "Fe", "Co", "Ni", "Cu")), ("the second row", "#0F6868", ("Zr", "Mo", "Ru", "Rh", "Pd")), ("the third row", "#7C3AED", ("W", "Re", "Os", "Ir", "Pt")))
COLUMN = {"Ti": 4, "Zr": 4, "Mo": 6, "W": 6, "Mn": 7, "Re": 7, "Fe": 8, "Ru": 8, "Os": 8, "Co": 9, "Rh": 9, "Ir": 9, "Ni": 10, "Pd": 10, "Pt": 10, "Cu": 11}


@figure("i3-14-common-and-rare-metals", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Metals in the order of their groups, with the mass in one kilogram of the crust on a scale of powers of ten. Iron has 56 grams, manganese one gram, cobalt 25 milligrams, molybdenum and tungsten one milligram, and "
            "ruthenium, rhodium, rhenium, osmium, iridium and platinum about a microgram.")
def crust(c):
    page(c, FULL, 3.1)
    x0, x1, y0, y1 = 1.7, 13.2, 1.15, 6.75
    fy = lambda v: y0 + (y1 - y0) * (math.log10(v) + 10.4) / 9.4
    fx = lambda g: x0 + 0.9 + (x1 - x0 - 1.9) * (g - 4) / 7
    for k, words in ((-10, "0.1 µg"), (-9, "1 µg"), (-8, "10 µg"), (-7, "0.1 mg"), (-6, "1 mg"), (-5, "10 mg"), (-4, "0.1 g"), (-3, "1 g"), (-2, "10 g"), (-1, "100 g")):
        c.segment((x0, fy(10.0 ** k)), (x1, fy(10.0 ** k)), color="light", width=0.6)
        say(c, x0 - 0.12, fy(10.0 ** k), words, pos="left", size="footnotesize")
    c.segment((x0, y0), (x1, y0), width=1.0)
    for g in (4, 6, 7, 8, 9, 10, 11):
        have = sorted((m for m in COLUMN if COLUMN[m] == g), key=lambda m: -CRUST[m])
        c.segment((fx(g), fy(CRUST[have[0]])), (fx(g), fy(CRUST[have[-1]])), color=SHORE, width=0.8)
        say(c, fx(g), y0 - 0.3, str(g), size="footnotesize")
    say(c, (x0 + x1) / 2, 0.35, "group of the table", size="footnotesize")
    say(c, 0.1, 7.45, bold("in one kilogram of the crust"), pos="right", size="small")
    for k, (words, hue, metals) in enumerate(PERIOD):
        c.circle((5.7 + 2.65 * k, 7.45), 0.11, fill=hue, color="white", width=0.6)
        say(c, 5.9 + 2.65 * k, 7.45, words, pos="right", size="footnotesize")
        for m in metals:
            x, y = fx(COLUMN[m]), fy(CRUST[m])
            side = {"Rh": -0.28, "Ir": 0.28, "Mo": -0.28, "W": 0.28, "Ru": -0.28, "Os": 0.28}.get(m, 0)
            if side:
                x += side / 2
            c.circle((x, y), 0.12, fill=hue, color="white", width=0.6)
            if m == "Os":
                say(c, x + 0.1, y + 0.3, m, size="footnotesize")
            else:
                left = side < 0 or m == "Re"
                say(c, x + (-0.2 if left else 0.2), y, m, pos="left" if left else "right", size="footnotesize")
            if m in SECOND:
                p = fy(SECOND[m])
                c.circle((x, p), 0.11, fill="white", color=hue, width=1.2)
                say(c, x - 0.2, p, m, pos="left", size="footnotesize", color="mutedtext")
    say(c, 1.9, fy(3.1e-10), "open marks: a second list", pos="right", size="footnotesize", color="mutedtext")


@figure("i3-14-three-open-questions", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Three panels. Can a common metal do the work of a rare one: cobalt adds hydrogen and carbon monoxide, 2023; a test that shows what does the work would decide. How does a radical join a metal: the clock of 2026 "
            "speaks for more than one step; to see nickel three in the reaction. What is a bond between metals: count and computation disagree; the energy to part the two.")
def three(c):
    page(c, FULL, 2.9)
    items = (("A common metal", "for a rare one?", ("2023: cobalt adds", "hydrogen and CO to", "alkenes, more slowly", "than rhodium"), ("a test that shows which", "cobalt does the work"), "Co"),
             ("How does a radical", "join a metal?", ("2026: a clock of rings", "speaks for several steps", "with nickel(III), and not", "for one step only"), ("nickel(III) seen while", "the reaction runs"), "Ni"),
             ("A line that no", "crystal shows?", ("2025: five pairs by the", "count are 3.4 by a", "computation, for the same", "crystal"), ("the energy that parts", "the two metals"), "Cr"))
    for k, (one, two, news, need, metal) in enumerate(items):
        x = 0.05 + 4.5 * k
        panel(c, x, 0.1, x + 4.36, 7.25)
        say(c, x + 0.2, 6.85, bold(one), pos="right", size="small")
        say(c, x + 0.2, 6.35, bold(two), pos="right", size="small")
        say(c, x + 0.2, 5.55, "newest answer found", pos="right", size="footnotesize", color=EMPTY)
        for i, w in enumerate(news):
            say(c, x + 0.2, 5.05 - 0.47 * i, w, pos="right", size="footnotesize")
        c.segment((x + 0.2, 3.05), (x + 4.16, 3.05), color=SHORE, width=0.8)
        say(c, x + 0.2, 2.65, "what would decide", pos="right", size="footnotesize", color=EMPTY)
        for i, w in enumerate(need):
            say(c, x + 0.2, 2.15 - 0.47 * i, w, pos="right", size="footnotesize")
        c.circle((x + 3.85, 0.65), 0.33, fill="#CBD5E1", color=METAL, width=1.0)
        say(c, x + 3.85, 0.65, ce(metal), size="footnotesize")


STEPS = (("a neighbour", "leaves or", "comes"), ("two come in:", "oxidative", "addition"), ("two go out:", "reductive", "elimination"), ("into a bond:", "insertion", "or back"), ("from metal", "to metal", ""), ("a ring", "of four", ""))
WHEELS = (("hydrogen", "Chapter 10", (1, 1, 1, 1, 0, 0)), ("carbon monoxide", "Chapter 11", (1, 1, 1, 1, 0, 0)), ("chains", "Chapter 12", (1, 0, 0, 1, 0, 0)), ("coupling", "Chapter 13", (1, 1, 1, 0, 1, 0)), ("exchange", "Chapter 13", (1, 0, 0, 0, 0, 1)))


@figure("i3-14-map-of-four-steps", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A table of wheels and steps. Hydrogen and carbon monoxide use four steps: a neighbour leaves or comes, oxidative addition, reductive elimination, insertion. Chains use the first and insertion. Coupling uses the first "
            "three and the hand from metal to metal. Exchange uses the first and a ring of four.")
def atlas(c):
    page(c, FULL, 2.6)
    x0, wide = 3.3, 1.7
    for k, words in enumerate(STEPS):
        x = x0 + (k + 0.5) * wide
        if k % 2 == 0:
            c.rounded_rect(x - wide / 2, 0.1, x + wide / 2, 6.55, 0.08, color=None, fill=tint(SHORE, 0.86))
        for i, w in enumerate(words):
            say(c, x, 6.2 - 0.42 * i, w, size="footnotesize")
    for i, (name, where, uses) in enumerate(WHEELS):
        y = 4.35 - 0.9 * i
        c.segment((0.1, y + 0.45), (13.36, y + 0.45), color=SHORE, width=0.7)
        say(c, 0.12, y + 0.16, bold(name), pos="right", size="small")
        say(c, 0.12, y - 0.22, where, pos="right", size="footnotesize", color="mutedtext")
        for k, use in enumerate(uses):
            c.circle((x0 + (k + 0.5) * wide, y), 0.2 if use else 0.13, fill=HOT if use else "white", color=HOT if use else SHORE, width=1.0)


@figure("i3-14-check-ask-the-four", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="A made-up abstract on a rhodium complex with a methyl group, two carbon monoxide and two phosphines, with the four questions beside it: how many electrons, where is an empty place, which step can come next, what was measured.")
def ask(c):
    page(c, FULL, 2.45)
    panel(c, 0.1, 0.1, 8.0, 6.1, fill="#FFFBEB", hue="#B45309")
    say(c, 0.35, 5.7, bold("made up"), pos="right", size="footnotesize", color=HOT)
    for k, w in enumerate(("A rhodium complex with a methyl group, two carbon", "monoxide and two phosphines, " + ce("[Rh(CH3)(CO)2(PR3)2]") + ",", "was studied in solution. Its crystal shows five",
                           "neighbours. Under carbon monoxide a band at", "1650 cm$^{-1}$ grows while the methyl signal fades.", "This proves that no neighbour leaves the metal", "before the methyl group moves.")):
        say(c, 0.35, 4.95 - 0.66 * k, w, pos="right", size="small")
    for k, (one, two) in enumerate((("How many", "electrons?"), ("Where is an", "empty place?"), ("Which step can", "come next?"), ("What was measured", "that says so?"))):
        y = 5.35 - 1.5 * k
        c.circle((8.75, y), 0.33, fill=tint(EMPTY, 0.8), color=EMPTY, width=1.1)
        say(c, 8.75, y, bold(str(k + 1)), size="small")
        say(c, 9.35, y + 0.22, one, pos="right", size="small")
        say(c, 9.35, y - 0.25, two, pos="right", size="small")


@figure("i3-14-summary-of-the-volume", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Four panels around methylcobalamin. How many electrons: 9 and 7 and 2 and 1, less 1, are 18. Where is an empty place: none, until the bond opens. Which step can come next: the bond opens in halves or to one side. "
            "What was measured: 131 kilojoules per mole in water, 198 pm.")
def four(c):
    page(c, FULL, 2.75)
    assert 9 + 7 + 2 + 1 - 1 == 18
    items = (("1  How many electrons?", ("cobalt 9, ring 7, base 2, methyl 1", "less 1 for the charge: 18")), ("2  Where is an empty place?", ("none, all six are taken", "one, when the methyl group has gone")),
             ("3  Which step can come next?", ("the bond from cobalt to carbon opens,", "in halves or to one side")), ("4  What was measured?", ("the length in a crystal: 198 pm", "the strength in water: 131 kJ/mol")))
    for k, (title, words) in enumerate(items):
        x, y = 0.05 + 6.73 * (k % 2), 3.6 - 3.5 * (k // 2)
        panel(c, x, y, x + 6.6, y + 3.3)
        say(c, x + 0.2, y + 2.95, bold(title), pos="right", size="small")
        for i, w in enumerate(words):
            say(c, x + 0.2, y + 0.77 - 0.45 * i, w, pos="right", size="footnotesize")
        at = (x + 3.3, y + 1.82)
        if k == 0:
            for i, n in enumerate(("9", "7", "2", "1", "-1")):
                c.rounded_rect(x + 0.6 + 0.85 * i, y + 1.45, x + 1.3 + 0.85 * i, y + 2.05, 0.08, color=METAL, width=1.0, fill=tint(HOT if i == 4 else SHORE, 0.8))
                say(c, x + 0.95 + 0.85 * i, y + 1.75, f"${n}$", size="small")
            say(c, x + 5.05, y + 1.75, "$=$ " + bold("18"), pos="right", size="small")
        elif k == 1:
            cobalt(c, at[0] - 1.5, at[1] - 0.05, "CH3", True, "Co", 0.62, low="")
            c.arrow((at[0] - 0.4, at[1]), (at[0] + 0.4, at[1]), color="ink", width=1.2)
            cobalt(c, at[0] + 1.5, at[1] - 0.05, "empty", True, "Co", 0.62, bond=SHORE, dash="dashed", low="")
        elif k == 2:
            for i, (w, n, m) in enumerate((("in halves", 1, 1), ("to the metal", 2, 0), ("to carbon", 0, 2))):
                u = x + 1.25 + 2.05 * i
                say(c, u - 0.45, y + 1.95, ce("Co"), size="small")
                say(c, u + 0.45, y + 1.95, ce("CH3"), size="small")
                for s, many in ((-0.45, n), (0.45, m)):
                    for j in range(many):
                        c.circle((u + s + 0.2 * (j - (many - 1) / 2), y + 1.65), 0.055, fill=HOT, color=HOT, width=0.4)
                say(c, u, y + 1.25, w, size="footnotesize", color="mutedtext")
        else:
            a, b = (at[0] - 1.1, at[1] + 0.05), (at[0] + 1.1, at[1] + 0.05)
            c.segment(a, b, color=HOT, width=2.4)
            c.circle(a, 0.32, fill="#CBD5E1", color=METAL, width=1.0)
            say(c, *a, ce("Co"), size="footnotesize")
            field(c, *b, "CH3", CARBON, w=0.4, size="footnotesize")
            c.arrow((at[0], at[1] - 0.45), (a[0], at[1] - 0.45), color="ink", width=0.8)
            c.arrow((at[0], at[1] - 0.45), (b[0], at[1] - 0.45), color="ink", width=0.8)


CARDS = (("(C5H5)2Fe", (("iron", 8), ("two rings", 10))), ("Cr(CO)6", (("chromium", 6), ("six CO", 12))), ("Mn2(CO)10, one half", (("manganese", 7), ("five CO, the bond", 11))), ("[PtCl3(C2H4)]^-", (("Pt, charge 1−", 11), ("three Cl, ethylene", 5))),
         ("W(CH3)6", (("tungsten", 6), ("six methyl", 6))), ("RhCl(PPh3)3", (("rhodium", 9), ("Cl, three P", 7))), ("[Rh(CO)2I2]^-", (("Rh, charge 1−", 10), ("two CO, two I", 6))), ("Pd(PPh3)2", (("palladium", 10), ("two P", 4))))


@figure("i3-14-wall-of-count-cards", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Eight count cards: ferrocene 18, Cr(CO)6 18, one half of Mn2(CO)10 18, the ion of Zeise 16, W(CH3)6 12, RhCl with three phosphines 16, the ion Rh(CO)2I2 minus 16, palladium with two phosphines 14.")
def wall(c):
    page(c, FULL, 2.45)
    want = (18, 18, 18, 16, 12, 16, 16, 14)
    for k, (name, lines) in enumerate(CARDS):
        total = sum(n for _, n in lines)
        assert total == want[k], name
        body, _, rest = name.partition(", ")
        card(c, 0.05 + 3.36 * (k % 4), 6.1 - 3.1 * (k // 4), ce(body) + (", " + rest if rest else ""), [(w, str(n)) for w, n in lines], str(total), w=3.24, h=0.6)


@figure("i3-14-problem-which-ending", size=(FULL, 1.95), aspect="auto", kind="story",
        alt="Three made-up cases. Before, each time, a metal M with a methyl group. Found afterwards: A, ethane, and the metal has one electron more. B, the methyl group on the nitrogen atom of a base, and no ethane. C, methane after contact with water.")
def ending(c):
    page(c, FULL, 1.95)
    cases = (("A", "C2H6", ("ethane is found, and the", "metal has one electron more")), ("B", "N-CH3^+", ("the methyl group sits on the", "nitrogen of a base; no ethane")), ("C", "CH4", ("methane is found after", "contact with water")))
    for k, (letter, f, words) in enumerate(cases):
        x = 0.05 + 4.5 * k
        panel(c, x, 0.55, x + 4.36, 4.85)
        say(c, x + 0.3, 4.5, bold(letter))
        a, b = (x + 0.65, 3.1), (x + 1.55, 3.1)
        c.segment(a, b, color=HOT, width=2.2)
        c.circle(a, 0.3, fill="#CBD5E1", color=METAL, width=1.0)
        say(c, *a, ce("M"), size="small")
        field(c, *b, "CH3", CARBON, w=0.4, size="footnotesize")
        c.arrow((x + 2.1, 3.1), (x + 2.75, 3.1), color="ink", width=1.4)
        field(c, x + 3.5, 3.1, f, NITROGEN if letter == "B" else CARBON, w=0.6, size="footnotesize")
        for i, w in enumerate(words):
            say(c, x + 2.18, 1.65 - 0.45 * i, w, size="footnotesize")
    say(c, 6.73, 0.2, "made-up observations", size="footnotesize", color="mutedtext")


@figure("i3-14-problem-tungsten-pair", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Three empty ladders with the levels sigma, two pi, delta, delta star, two pi star and sigma star, for pairs of tungsten five, tungsten three and tungsten two.")
def empty_ladders(c):
    page(c, FULL, 2.6)
    for k, name in enumerate(("tungsten(V)", "tungsten(III)", "tungsten(II)")):
        x = 2.4 + 4.45 * k
        say(c, x, 6.25, bold(name), size="small")
        for words, y, many in (("σ", 1.1, 1), ("π", 1.85, 2), ("δ", 2.65, 1), ("δ*", 3.6, 1), ("π*", 4.4, 2), ("σ*", 5.15, 1)):
            flight(c, x, y, many, HOT if "*" in words else METAL, (), w=0.8, gap=0.25)
            say(c, x - 1.35, y, words, size="small", color=HOT if "*" in words else "ink")
        c.segment((x - 1.6, 3.12), (x + 1.4, 3.12), color=SHORE, width=0.8, dash="dashed")
        say(c, x, 0.35, r"electrons \underline{\hspace{0.6cm}}   order \underline{\hspace{0.6cm}}", size="footnotesize")
