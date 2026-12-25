"""F6, Chapter 6, fig:atw-formula. One analysis, 7 to 1, and three formulas of water. The still picture of the moving figure atw-formula-slider."""

from _f6_06 import ATOM, FULL, GREY, INK, SOURCE, W, box, ch, figure, group, page, say, tidy, tint


RATIO = 7
THREE = (("HO", "HO", 1, 1), ("H2O", "HOH", 2, 1), ("HO2", "OHO", 1, 2))         # hydrogens and oxygens
assert [RATIO * h / o for _, _, h, o in THREE] == [7, 14, 3.5]


@figure("f6-06-formula-slider", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Three columns for the formulas HO, H2O and HO2. On top the particle as circles with weights: 1 and 7; 1, 14 and 1; "
            "3.5, 1 and 3.5. Under them the weight of an atom of oxygen: 7, 14 and 3.5. At the foot of each column the same two "
            "bars: hydrogen 1 part, oxygen 7 parts.")
def formula_slider(c):
    page(c, FULL, 2.95)
    for k, (formula, atoms, h, o) in enumerate(THREE):
        x, weight = 2.25 + 4.49 * k, RATIO * h / o
        c.rounded_rect(x - 2.15, 0.05, x + 2.15, 7.4, 0.12, color=GREY, width=0.8, fill="white")
        say(c, x, 6.85, "if water is " + ch(formula), size="normalsize")
        group(c, x, 5.6, list(atoms), 0.5, [tidy(weight) if a == "O" else "1" for a in atoms], size="normalsize")
        say(c, x, 4.5, rf"an atom of oxygen has \textbf{{{tidy(weight)}}}", color=ATOM["O"])
        c.segment((x - 1.95, 3.75), (x + 1.95, 3.75), color=GREY, width=0.6, dash="dashed")
        say(c, x, 3.3, "the balance says", color=SOURCE)
        for y, part, name in ((2.2, 1, "H"), (0.95, RATIO, "O")):
            say(c, x - 1.9, y + 0.52, f"{'hydrogen' if name == 'H' else 'oxygen'}, {part} part{'s' if part > 1 else ''}", pos="right", color=INK)
            box(c, x - 1.85, y - 0.2, x - 1.85 + 0.5 * part, y + 0.22, tint(ATOM[name], 0.55), ATOM[name], 0.9)
    assert W > 2.25 + 4.49 * 2 + 2.15
