"""P3, Chapter 3, fig:tab-count. The gas before and after five reactions."""

from _p3_03 import GREY, HEAT, MATTER, RT, STOCK, STRUT, page, rect, tint, words

from chb.figlib import FULL, figure

ROWS = ((r"$\mathrm{C(s) + O_2(g) \rightarrow CO_2(g)}$", 1, 1),
        (r"$\mathrm{CH_4(g) + 2\,O_2(g) \rightarrow CO_2(g) + 2\,H_2O(l)}$", 3, 1),
        (r"$\mathrm{H_2(g) + \frac{1}{2}O_2(g) \rightarrow H_2O(l)}$", 1.5, 0),
        (r"$\mathrm{N_2(g) + 3\,H_2(g) \rightarrow 2\,NH_3(g)}$", 4, 2),
        (r"$\mathrm{Zn(s) + 2\,H^+(aq) \rightarrow Zn^{2+}(aq) + H_2(g)}$", 0, 1))


def moles(c, x, y, n, col):
    """One dot for a mole of gas, and one half of a dot for one half."""
    if n == 0:
        words(c, x, y, "none", GREY)
        return
    whole, r = int(n), 0.14
    wide = 0.38 * (whole + (n > whole) - 1)
    for k in range(whole):
        c.circle((x - wide / 2 + 0.38 * k, y), r, n=24, fill=col, color=None)
    if n > whole:
        o = x - wide / 2 + 0.38 * whole
        c.circle((o, y), r, n=24, fill=None, color=col, width=0.8)
        c.path([(o, y - r), (o, y + r), *[(o - r * (1 - (k / 8) ** 2) ** 0.5, y + r * k / 8) for k in range(8, -9, -1)]], closed=True, fill=col, color=None)


@figure("p3-03-count-the-gas", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table with the moles of gas before and after. Carbon: 1 and 1, change 0. Methane: 3 and 1, change minus 2, minus 4.96 kJ/mol. Hydrogen: 1.5 and "
            "none, minus 3.72. Ammonia: 4 and 2, minus 4.96. Zinc in acid: none and 1, plus 2.48.")
def count(c):
    page(c, FULL, 2.55)
    top, step = 5.15, 0.92
    x = (0.25, 7.6, 9.3, 10.75, 12.5)
    words(c, x[0], 6.0, "reaction", STOCK, pos="right")
    for q, t in zip(x[1:], ("gas before", "gas after", r"$\Delta n_\mathrm{gas}$", r"$RT\,\Delta n_\mathrm{gas}$")):
        words(c, q, 6.0, t, STOCK, size="footnotesize")
    c.segment((0.1, 5.68), (13.36, 5.68), color="ink", width=1.0)
    for k, (t, a, b) in enumerate(ROWS):
        y = top - step * k
        if k % 2:
            rect(c, 0.1, y - step / 2, 13.36, y + step / 2, tint(GREY, 0.93), None)
        c.text((x[0], y), STRUT + t, pos="right", gap=0, size="footnotesize")
        moles(c, x[1], y, a, MATTER)
        moles(c, x[2], y, b, MATTER)
        d = b - a
        words(c, x[3], y, f"${d:+g}$" if d else "$0$")
        words(c, x[4], y, f"${d * RT:+.2f}$" if d else "$0$", HEAT)
    c.segment((0.1, top - 4.5 * step), (13.36, top - 4.5 * step), color="ink", width=0.8)
    words(c, 13.3, 0.5, "each dot is 1 mol of gas; last column in kJ/mol", "mutedtext", pos="left", size="footnotesize")
