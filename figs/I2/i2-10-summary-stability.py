"""I2, Chapter 10, fig:stb-summary. The chapter on one page: constants, sums, shares, mean number, and the way between them."""
from _i2 import STRUT, page

from chb.figlib import FULL, figure, tint

H = 3.1
STEP, SUM, SHARE, MEAN = "#1D4ED8", "#0E7490", "#7C3AED", "#0F6868"


def box(c, x, y, w, h, hue, title, formula):
    c.rounded_rect(x, y, x + w, y + h, 0.14, color=hue, width=1.3, fill=tint(hue, 0.93))
    c.text((x + w / 2, y + h - 0.38), STRUT + title, gap=0, color=hue)
    c.label((x + w / 2, y + (h - 0.6) / 2), formula, pos="center", gap=0)


@figure("i2-10-summary-stability", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four boxes with arrows between them. The steps give the sums, the sums and the free ligand give the shares, the shares give the mean "
            "number, and the mean number together with the amounts gives the free ligand back.")
def summary(c):
    page(c, FULL, H)
    box(c, 0.2, 5.35, 5.5, 2.2, STEP, "one step", r"K_n = \frac{[\mathrm{ML}_n]}{[\mathrm{ML}_{n-1}]\,[\mathrm{L}]}")
    box(c, 7.75, 5.35, 5.5, 2.2, SUM, "all steps up to the $n$th", r"\beta_n = K_1 K_2 \cdots K_n")
    box(c, 7.75, 1.9, 5.5, 2.2, SHARE, "share", r"\alpha_n = \frac{\beta_n[\mathrm{L}]^n}{\sum_j \beta_j[\mathrm{L}]^j}")
    box(c, 0.2, 1.9, 5.5, 2.2, MEAN, "mean number", r"\bar n = \sum_n n\,\alpha_n = \frac{c_\mathrm{L} - [\mathrm{L}]}{c_\mathrm{M}}")
    c.arrow((5.8, 6.45), (7.65, 6.45), color="ink", width=1.5)
    c.text((6.72, 6.8), STRUT + "multiply", gap=0, color="mutedtext")
    c.arrow((10.5, 5.27), (10.5, 4.18), color="ink", width=1.5)
    c.text((10.35, 4.72), STRUT + "with free ligand", pos="left", gap=0, color="mutedtext")
    c.arrow((7.65, 3.0), (5.8, 3.0), color="ink", width=1.5)
    c.text((6.72, 3.35), STRUT + "add up", gap=0, color="mutedtext")
    c.path([(2.95, 1.82), (3.3, 1.2), (4.2, 0.85), (6.7, 0.75), (9.2, 0.85), (10.1, 1.2), (10.45, 1.8)], color="ink", width=1.5, arrow="->")
    c.label((6.7, 0.35), r"[\mathrm{L}] + c_\mathrm{M}\,\bar n = c_\mathrm{L}", pos="center", gap=0)
    c.text((6.7, 1.15), STRUT + "back to the free ligand", gap=0, color="mutedtext")
