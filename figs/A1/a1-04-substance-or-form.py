"""A1, Chapter 4, fig:spc-substance-form. Two labels that name substances, one solution that holds forms."""

from _a1_04 import CIT, CITRIC, GREY, SODIUM, STRUT, counts, form, page, places

from chb.figlib import FULL, figure

COLOURS = "real"
N = counts(CITRIC, 4.76, 30)
assert N == [0, 15, 15, 0]


@figure("a1-04-substance-or-form", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="On the left two jars with white powder and the labels citric acid and sodium citrate. Two arrows lead into one beaker. In it are fifteen dots with the "
            "digit 1, fifteen with the digit 2, and grey sodium ions. No dot shows from which jar it came.")
def labels(c):
    page(c, FULL, 2.7)
    c.view(0, 2.54 * FULL, -0.55, 2.54 * 2.7 - 0.55)
    c.text((1.95, 6.0), STRUT + "substances: what you weigh")
    c.text((9.3, 6.0), STRUT + "forms: what is there afterwards")
    for y, name in ((3.35, "citric acid"), (0.45, "sodium citrate")):
        c.rounded_rect(0.85, y, 3.05, y + 1.85, 0.15, fill="#F5F7F9", color="#5B6472", width=1.0)
        c.polygon([(0.92, y + 0.07), (2.98, y + 0.07), (2.98, y + 1.35), (2.3, y + 1.52), (1.5, y + 1.42), (0.92, y + 1.5)], fill="white", color="#B9C0C9", width=0.6)
        c.rounded_rect(0.75, y + 1.85, 3.15, y + 2.15, 0.08, fill="#8A929E", color="#5B6472", width=0.8)
        c.rounded_rect(0.72, y + 0.35, 3.18, y + 1.0, 0.07, fill="white", color="#5B6472", width=0.8)
        c.text((1.95, y + 0.675), STRUT + name)
    c.arrow((3.45, 4.2), (5.4, 3.5), color=GREY, width=1.2)
    c.arrow((3.45, 1.3), (5.4, 2.0), color=GREY, width=1.2)
    c.polygon([(5.8, 0.5), (12.8, 0.5), (12.8, 4.7), (5.8, 4.7)], fill="#F1F6FA", color=None)
    c.path([(5.75, 5.3), (5.75, 0.45), (12.85, 0.45), (12.85, 5.3)], color="#5B6472", width=1.2)
    kinds = [1] * 15 + [2] * 15 + ["Na"] * 45
    for (x, y), k in zip(places(75, (6.1, 0.8, 12.5, 4.4), 0.45, 8), kinds, strict=True):
        if k == "Na":
            c.circle((x, y), 0.13, n=20, fill=SODIUM, color=GREY, width=0.5)
            c.text((x, y), "+", size="footnotesize")
        else:
            form(c, x, y, k, 0.21)
    c.text((9.3, 0.02), STRUT + f"15 {CIT[1]}, 15 {CIT[2]} and 45 " + r"$\mathrm{Na^+}$", color="mutedtext")
