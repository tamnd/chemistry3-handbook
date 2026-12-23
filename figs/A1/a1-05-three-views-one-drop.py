"""A1, Chapter 5, fig:abt-three-views. One drop of base in the red flask: what you see, what the ions do, what the symbols say."""

from _a1_05 import ANALYTE, GREY, PRODUCT, STRUT, TITRANT, burette, drop, flask, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
ch.conserved({"H3O+": 1, "OH-": 1}, {"H2O": 2})


@figure("a1-05-three-views-one-drop", size=(FULL, 2.85), aspect="auto", kind="three-views",
        alt="Three views. What you see: a drop falls into a red flask, and the flask stays red. What the particles do: two hydroxide ions meet two of "
            "seven oxonium ions, and sodium and chloride ions stay as they are. What the symbols say: oxonium and hydroxide give two water, 5 of 247.5 micromoles.")
def views(c):
    page(c, FULL, 2.85)
    y0, y1 = 0.25, 6.35
    for x0, x1, head in ((0.1, 3.45, "What you see"), (3.7, 8.8, "What the particles do"), (9.05, 13.36, "What the symbols say")):
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="#9AA3AF", width=0.8)
        c.text(((x0 + x1) / 2, y1 + 0.38), STRUT + head)
    flask(c, 1.78, 1.05, 2.5, "#D2454F", 0.36)
    burette(c, 1.78, 3.95, 2.2, 0.6)
    drop(c, 1.78, 3.55, 0.085)
    c.text((1.78, 0.6), STRUT + "red stays red", color="mutedtext")

    def particle(x, y, tex, colour, pale=False):
        c.circle((x, y), 0.4, n=40, fill=tint(colour, 0.9 if pale else 0.75), color=colour, width=0.6 if pale else 1.1)
        c.label((x, y), ch.tex(tex), pos="center", size="footnotesize", gap=0, color=colour if not pale else "mutedtext")

    for x, y in ((4.25, 5.8), (8.25, 5.8), (4.3, 0.8), (8.2, 0.85), (6.25, 0.8)):
        particle(x, y, "H3O+", ANALYTE)
    for x, y in ((4.2, 3.55), (5.2, 1.35), (8.35, 3.5), (6.25, 5.8), (7.2, 1.3)):
        particle(x, y, "Cl-", GREY, True)
    for x, y in ((5.25, 5.5), (7.25, 5.6)):
        particle(x, y, "Na+", GREY, True)
    for y in (4.2, 2.62):
        particle(4.95, y, "OH-", TITRANT)
        particle(5.8, y, "H3O+", ANALYTE)
        c.arrow((6.32, y), (6.86, y), width=1.2)
        for dy in (-0.42, 0.42):
            particle(7.35, y + dy, "H2O", PRODUCT)
    x = 11.2
    c.label((x, 5.35), ch.tex("H3O+") + "+" + ch.tex("OH-"), pos="center", gap=0)
    c.arrow((x, 4.95), (x, 4.35), width=1.2)
    c.label((x, 3.95), "2\\," + ch.tex("H2O"), pos="center", gap=0)
    c.text((x, 2.85), STRUT + "in the flask: 247.5 µmol", color=ANALYTE)
    c.text((x, 2.2), STRUT + "in the drop: 5.0 µmol", color=TITRANT)
    c.text((x, 1.55), STRUT + "left: 242.5 µmol")
    c.text((x, 0.9), STRUT + "pH 2.00, then 2.01", color="mutedtext")
