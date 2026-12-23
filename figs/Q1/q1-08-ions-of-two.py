"""Q1, Chapter 8, fig:hli-ions-of-two. The price of the first electron for nine nuclei with two electrons, table and formula."""

from _q1_08 import INK, IONS, MOST, TOTAL, frame, page, price, text

from chb.figlib import figure

H = 3.0
NAMES = {2: r"$\mathrm{He}$", 6: r"$\mathrm{C}^{4+}$", 8: r"$\mathrm{O}^{6+}$", 10: r"$\mathrm{Ne}^{8+}$", 20: r"$\mathrm{Ca}^{18+}$"}


@figure("q1-08-ions-of-two", size=(MOST, H), kind="graph",
        alt="The price of the first electron in electronvolts against the charge of the nucleus. Nine dots from helium, 25, to the calcium ion with two electrons, 5129. They lie on a curve that rises ever faster, and no dot is off the curve.")
def row(c):
    page(c, MOST, H)
    f = frame(c, (0, 21), (0, 5500), (1.55, 0.95, 11.4, 6.75))
    f.axes("Z", r"\mathrm{price}", "", "eV", xticks=(0, 5, 10, 15, 20), yticks=(0, 1000, 2000, 3000, 4000, 5000), over=0.3)
    f.curve(price, 1.1, 20.5, color=TOTAL, width=1.4)
    for _, z, e in IONS:
        c.point(f(z, e), r=2.6, color=INK)
        if z in NAMES:
            text(c, *f(z, e), NAMES[z], INK, "above left" if z == 2 else "below right", gap=0.5 if z == 6 else 3)
