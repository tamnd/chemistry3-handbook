"""P7, Chapter 5, fig:nst-kinds-of-border. Four borders, who crosses, and what stands under the logarithm."""

from _p7 import STRUT, WATER, electron, ion, page, plate, tint

from chb.figlib import FULL, figure

ROWS = (("silver", "the ion", r"\mathrm{Ag^+ + e^- \to Ag}", r"\frac{1}{a(\mathrm{Ag^+})}", "ion"),
        ("platinum", "an electron", r"\mathrm{Fe^{3+} + e^- \to Fe^{2+}}", r"\frac{a(\mathrm{Fe^{2+}})}{a(\mathrm{Fe^{3+}})}", "electron"),
        ("platinum", "an electron", r"\mathrm{2\,H^+ + 2\,e^- \to H_2}", r"\frac{p(\mathrm{H_2})/p^\circ}{a(\mathrm{H^+})^2}", "electron"),
        ("silver, coated", "the ion", r"\mathrm{AgCl + e^- \to Ag + Cl^-}", r"a(\mathrm{Cl^-})", "coat"))


@figure("p7-05-kinds-of-border", size=(FULL, 3.3), kind="drawing",
        alt="A table with four rows. Silver: the ion crosses, and one over the activity of the silver ion stands under the logarithm. Platinum with two irons: an electron "
            "crosses, and the ratio of the activities stands there. Platinum with hydrogen: the pressure over the square of the activity of the proton. Silver with a coat of "
            "silver chloride: the activity of chloride.")
def kinds(c):
    page(c, FULL, 3.3)
    for x, words in ((1.9, "border"), (4.9, "who crosses"), (8.05, "half reaction"), (11.65, r"$a_\mathrm{red}/a_\mathrm{ox}$")):
        c.text((x, 8.0), STRUT + words, color="mutedtext")
    c.segment((0.2, 7.65), (13.2, 7.65), width=0.9)
    for k, (metal, who, half, under, what) in enumerate(ROWS):
        y = 6.7 - 1.85 * k
        c.path([(1.9, y - 0.65), (3.5, y - 0.65), (3.5, y + 0.25), (1.9, y + 0.25)], closed=True, color=None, fill=tint(WATER, 0.8))
        plate(c, 0.3, y - 0.65, 1.9, y + 0.25, "#A7AFB8" if "silver" in metal else "#57606B")
        c.text((1.1, y + 0.25), STRUT + metal, pos="above", gap=1)
        if what == "coat":
            c.path([(1.9, y - 0.65), (2.15, y - 0.65), (2.15, y + 0.25), (1.9, y + 0.25)], closed=True, width=0.6, fill="#EDEBE4")
            ion(c, 2.95, y - 0.45, -1, r=0.14)
        if what == "electron":
            c.arrow((1.15, y - 0.2), (2.75, y - 0.2), width=1.1, both=True)
            electron(c, 1.9, y - 0.2, r=0.13)
        else:
            c.arrow((1.15, y - 0.2), (2.85, y - 0.2), width=1.1, both=True)
            ion(c, 2.02 if what == "coat" else 1.9, y - 0.2, 1, r=0.15)
        c.text((4.9, y - 0.2), STRUT + who)
        c.label((8.05, y - 0.2), half, pos="center")
        c.label((11.65, y - 0.2), under, pos="center")
        if k < 3:
            c.segment((0.2, y - 1.0), (13.2, y - 1.0), width=0.4, color="muted")
