"""I3, Chapter 7, Section 7, the summary and the problems: fig:oxa-page, fig:oxa-summary, fig:oxa-pressures, fig:oxa-pressures-answer, fig:oxa-products."""

from _i3 import GIFT, SHORE, bold, ce, page, panel, say
from _i3_07 import BACK, DOWN, FRONT, IODINE, LEFT, LETTERS, NEW, OLD, RIGHTWARD, UP, built, data, graph, rows
from _i3_complex import draw
from chb.figlib import FULL, figure, tint

GAS = [tuple(float(r[k]) for k in ("pressure_bar", "k_observed_per_s", "error")) for r in data("hydrogen.csv")]


@figure("i3-07-number-that-does-not-fit", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A sheet with numbers for two rhodium complexes. The ion with two carbon monoxide: 50 and minus 165, at 185 degrees 0.046, at 25 degrees 2.7 times ten "
            "to the minus five. The complex with dppms: 41 and minus 166, 0.43, and 1.1 times ten to the minus four. Below, a remark: about 40 times larger.")
def sheet(c):
    page(c, FULL, 2.5)
    rows(c, 0.2, 6.1, (4.9, 4.1, 4.06), [
        ["iodomethane and", ce("[Rh(CO)2I2]^-"), ce("[RhI(CO)(dppms)]")],
        [r"$\Delta H^\ddagger$ in kJ/mol", r"$50 \pm 1$", r"$41 \pm 1$"],
        [r"$\Delta S^\ddagger$ in J/(mol K)", r"$-165 \pm 4$", r"$-166 \pm 4$"],
        [r"$k$ at 185 °C in L/(mol s)", r"$0.046$", r"$0.43$"],
        [r"$k$ at 25 °C in L/(mol s)", r"$2.7 \times 10^{-5}$", r"$1.1 \times 10^{-4}$"]], h=0.82)
    c.rounded_rect(0.2, 0.45, 13.26, 1.45, 0.1, color=SHORE, width=0.9, fill="#F8FAFC")
    say(c, 6.73, 0.95, "beside the last number on the right: “ca. 40 times larger” than for the ion on the left")


@figure("i3-07-summary-plus-two", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left a metal, right the same metal with two new neighbours X and Y. The arrow to the right is oxidative addition, plus two for the neighbours, the "
            "total and the number. The arrow to the left is reductive elimination, minus two for each.")
def summary(c):
    page(c, FULL, 2.6)
    draw(c, (2.0, 3.9), built("M", ("P", LEFT), ("P", RIGHTWARD), ("P", FRONT), ("P", BACK)), 33, 24, 0.55, ("M",))
    draw(c, (11.45, 3.9), built("M", ("P", LEFT), ("P", DOWN), ("P", FRONT), ("P", BACK), ("Cl", UP), ("Cl", RIGHTWARD)), 33, 24, 0.55, ("M",))
    c.arrow((4.3, 5.2), (9.2, 5.2), color=GIFT, width=1.8)
    say(c, 6.75, 5.65, bold("oxidative addition") + " of X\u2013Y")
    c.arrow((9.2, 2.6), (4.3, 2.6), color=NEW, width=1.8)
    say(c, 6.75, 2.15, bold("reductive elimination") + " of X\u2013Y")
    for k, (w, a, b) in enumerate((("neighbours", "+2", "-2"), ("total", "+2", "-2"), ("number", "+2", "-2"))):
        x = 5.05 + 1.75 * k
        say(c, x, 3.9, w)
        say(c, x, 4.6, f"${a}$", color=GIFT, size="large")
        say(c, x, 3.2, f"${b}$", color=NEW, size="large")
    say(c, 2.0, 1.55, "for example")
    say(c, 2.0, 1.05, r"16 electrons, $\mathrm{d}^8$")
    say(c, 11.45, 1.55, "X and Y side by side")
    say(c, 11.45, 1.05, r"18 electrons, $\mathrm{d}^6$")
    say(c, 6.75, 0.4, "The name tells the result. The way there is one of three, and only an experiment tells which.", color="mutedtext")


def pressures(c, lines):
    X, Y = graph(c, (1.6, 1.35, 9.0 if lines else 12.6, 6.4), (0, 7), (0, 6), range(8), range(0, 7), "pressure of hydrogen in bar",
                 "observed constant per second")
    if lines:
        c.segment((X(0), Y(0)), (X(7), Y(7 * 0.7568)), color=NEW, width=1.5)
        c.segment((X(0.9809 / 0.95616), Y(0)), (X(7), Y(-0.9809 + 7 * 0.95616)), color=IODINE, width=1.5, dash="dashed")
    for p, k, e in GAS:
        c.segment((X(p), Y(k - e)), (X(p), Y(k + e)), color="ink", width=1.0)
        for s in (-1, 1):
            c.segment((X(p) - 0.08, Y(k + s * e)), (X(p) + 0.08, Y(k + s * e)), color="ink", width=1.0)
        c.circle((X(p), Y(k)), 0.1, fill=OLD, color=OLD, width=1)
        if not lines:
            say(c, X(p) + (0.2 if k in (2.1, 3.7) else -0.2), Y(k) + (-0.3 if k in (2.1, 3.7) else 0.3), f"{p:.2f} bar, {k:g}",
                pos="right" if k in (2.1, 3.7) else "left")
    return X, Y


@figure("i3-07-problem-rate-table", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four points with error bars: at 3.31 bar 2.1, at 4.42 bar 3.5, at 5.1 bar 3.7 and at 6.02 bar 4.8 per second. No line is drawn.")
def table(c):
    page(c, FULL, 2.7)
    pressures(c, False)


@figure("i3-07-answer-rate-table", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The four points with two lines. One goes through zero and has the slope 0.76. The other fits the points without this demand, has the slope 0.96 and "
            "meets the axis at one bar.")
def answer(c):
    page(c, FULL, 2.7)
    pressures(c, True)
    c.segment((9.5, 5.4), (10.2, 5.4), color=NEW, width=1.5)
    say(c, 10.35, 5.4, "through zero", pos="right")
    say(c, 10.35, 4.9, "slope 0.76", pos="right", color="mutedtext")
    c.segment((9.5, 3.9), (10.2, 3.9), color=IODINE, width=1.5, dash="dashed")
    say(c, 10.35, 3.9, "free line", pos="right")
    say(c, 10.35, 3.4, "slope 0.96", pos="right", color="mutedtext")
    say(c, 10.35, 2.9, "per bar and second", pos="right", color="mutedtext")


@figure("i3-07-problem-judge-three-products", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Three drawings of iridium with methyl. A: methyl above and iodide below, opposite each other. B: methyl above and iodide on the right, side by side. "
            "C: methyl above, no iodide on the metal, the charge plus one, and a free iodide ion beside it. The two phosphines are at the front and at the back each time.")
def products(c):
    page(c, FULL, 2.6)
    kinds = (("A", (("CO", LEFT), ("Cl", RIGHTWARD), ("I", DOWN)), "iodide opposite"),
             ("B", (("CO", DOWN), ("Cl", LEFT), ("I", RIGHTWARD)), "iodide beside"),
             ("C", (("CO", LEFT), ("Cl", RIGHTWARD)), "iodide free"))
    for k, (word, near, note) in enumerate(kinds):
        x = 2.25 + 4.48 * k
        panel(c, x - 2.15, 0.1, x + 2.15, 6.5)
        say(c, x - 1.85, 6.1, bold(word))
        draw(c, (x, 3.5), built("Ir", ("CH3", UP), ("P", FRONT), ("P", BACK), *near), 33, 20, 0.6, LETTERS)
        say(c, x, 0.5, note)
        if word == "C":
            say(c, x + 1.85, 6.1, "$+$", pos="left", size="large")
            c.circle((x + 1.35, 1.45), 0.27, fill=tint(IODINE, 0.62), color=IODINE, width=1)
            say(c, x + 1.35, 1.45, ce("I^-"))
