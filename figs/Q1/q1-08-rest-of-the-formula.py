"""Q1, Chapter 8, fig:hli-rest-of-the-formula. Table minus formula for the nine ions."""

from _q1_08 import GREY, INK, IONS, MOST, frame, math, page, price, text

from chb.figlib import figure

H = 2.9
NAMES = {2: r"$\mathrm{He}$", 6: r"$\mathrm{C}^{4+}$", 10: r"$\mathrm{Ne}^{8+}$", 20: r"$\mathrm{Ca}^{18+}$"}


@figure("q1-08-rest-of-the-formula", size=(MOST, H), kind="graph",
        alt="Table minus formula in electronvolts against the charge of the nucleus, on an axis with equal steps from 2 to 4, 8 and 16. Seven dots from helium to oxygen lie nearly flat between 1.5 and 2. Neon has 2.65, and calcium lies far above, at 24.")
def rest(c):
    page(c, MOST, H)
    f = frame(c, (0.8, 4.6), (0, 25), (1.2, 0.95, 11.3, 6.45))
    f.axes("Z", r"\mathrm{rest}", "", "eV", xticks=(1, 2, 3, 4), xticklabels=("2", "4", "8", "16"), yticks=(0, 5, 10, 15, 20, 25), over=0.3)
    pts = [(math.log2(z), e - price(z)) for _, z, e in IONS]
    c.path([f(*p) for p in pts], color=GREY, width=0.9)
    for (_, z, _), p in zip(IONS, pts):
        c.point(f(*p), r=2.6, color=INK)
        if z == 10:
            text(c, *f(p[0] + 0.05, 1.1), f"{NAMES[z]}: {p[1]:.1f}", INK, "right")
        elif z in NAMES:
            text(c, *f(*p), f"{NAMES[z]}: {p[1]:.1f}", INK, "left" if z == 20 else "above", gap=6)
