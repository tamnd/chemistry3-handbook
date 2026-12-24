"""F6, Chapter 5, fig:tpo-other-calx. The share of oxygen in five calces, computed from their formulas."""

from _f6_05 import GREY, MASS, TODAY, box, figure, page, say, tint

O = MASS["O"]
SHARE = {"mercury(II) oxide": 100 * O / (MASS["Hg"] + O), "lead(II) oxide": 100 * O / (MASS["Pb"] + O), "red lead": 400 * O / (3 * MASS["Pb"] + 4 * O),
         "zinc oxide": 100 * O / (MASS["Zn"] + O), "copper(II) oxide": 100 * O / (MASS["Cu"] + O)}
assert [round(v, 1) for v in SHARE.values()] == [7.4, 7.2, 9.3, 19.7, 20.1]


@figure("f6-05-problem-other-calx", size=(4.77, 2.35), aspect="auto", kind="graph",
        alt="Five bars from the left, percent of oxygen. Mercury(II) oxide 7.4, lead(II) oxide 7.2, red lead 9.3, zinc oxide 19.7, "
            "copper(II) oxide 20.1.")
def problem_other_calx(c):
    page(c, 4.77, 2.35)
    x = lambda q: 3.45 + 7.6 * q / 25
    c.segment((x(0), 0.95), (x(25), 0.95), color=GREY, width=1.0)
    for q in range(0, 26, 5):
        c.segment((x(q), 0.86), (x(q), 1.04), color=GREY, width=1.0)
        say(c, x(q), 0.6, str(q), color=GREY)
    say(c, x(12.5), 0.2, "percent of oxygen", color=GREY)
    for k, (name, share) in enumerate(SHARE.items()):
        y = 5.4 - 0.92 * k
        box(c, x(0), y - 0.28, x(share), y + 0.28, tint(TODAY, 0.6), TODAY, 1.1)
        say(c, 0.1, y, name, pos="right")
        say(c, x(share) + 0.15, y, f"{share:.1f}", pos="right", color=TODAY)
