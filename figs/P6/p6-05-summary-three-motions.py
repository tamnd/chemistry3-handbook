"""P6, Chapter 5, fig:stp-summary. Three motions with step, sum and heat."""

from _p6_05 import CO, ENERGY, FULL, GREY, MANY, SMALL, THETA_V, WAY, arrow, page, spin_arrow, two_atoms, words

from chb.figlib import figure


@figure("p6-05-summary-three-motions", size=(FULL, 3.2), kind="drawing",
        alt="A table with three rows. Flying: the step is nothing, the sum is V over Lambda cubed, the heat three halves R. "
            "Turning: the step for CO is 2.8 kelvin, the sum T over s theta, the heat R. Shaking: the step for CO is 3084 kelvin, "
            "the sum one over one minus e to the minus theta over T, the heat up to R.")
def f(c):
    page(c, FULL, 3.2)
    xs = (3.55, 6.1, 9.2, 12.1)
    for x, s in zip(xs, ("motion", r"$\theta$ for CO", "sum", "heat, awake")):
        words(c, x, 7.55, s)
    c.segment((0.4, 7.15), (13.1, 7.15), width=0.8)
    for y in (5.0, 2.75):
        c.segment((0.4, y), (13.1, y), width=0.3, color=GREY)
    rows = ((6.05, "flying", WAY, "nearly 0", r"$\frac{V}{\Lambda^3}$", r"$\frac32R$"),
            (3.9, "turning", MANY, f"{CO:.1f} K", r"$\frac{T}{s\,\theta_\mathrm{r}}$", "$R$"),
            (1.65, "shaking", ENERGY, f"{THETA_V['CO']:.0f} K", r"$\frac{1}{1-\mathrm{e}^{-\theta_\mathrm{v}/T}}$", "$R$"))
    for y, name, color, step, total, heat in rows:
        two_atoms(c, 1.5, y, "C", "O", turn=0 if name == "shaking" else 25)
        words(c, xs[0], y, name, color=color)
        words(c, xs[1], y, step)
        words(c, xs[2], y, total)
        words(c, xs[3], y, heat, color=ENERGY)
    y = 6.05
    arrow(c, (2.1, y + 0.05), (2.75, y + 0.3), color=WAY, width=1.4)
    for a in (50, 230):
        spin_arrow(c, 1.5, 3.9, 0.7, a, a + 105, color=MANY, width=1.4)
    for k in (-1, 1):
        arrow(c, (1.5 + 0.56 * k, 1.65), (1.5 + 0.98 * k, 1.65), color=ENERGY, width=1.4)
    words(c, 6.75, 0.35, r"$\theta$ much larger than $T$: asleep. $\theta$ much smaller than $T$: awake.", size=SMALL, color=GREY)
