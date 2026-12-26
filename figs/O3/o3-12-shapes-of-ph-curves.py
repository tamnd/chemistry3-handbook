"""O3, Chapter 12: shapes of ph curves."""

from _o3_12 import KW, total
from _o3_12_draw import FULL, page, axes, curve, FREE, GREY, model, np, OUT, words, figure


@figure("o3-12-shapes-of-ph-curves", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Four small graphs of lg k against pH: a V with acid and base arms, a U with a flat floor, an L that falls and "
            "stays flat, and a curve that rises and then bends down to a flat part near pH 4.")
def shapes_of_ph_curves(c):
    page(c, FULL, 2.55)
    x = np.linspace(0, 14, 281)
    h = 10.0 ** -x
    cases = (("V", "acid and base", np.log10(total(x, (1e-12, 1e-2, 1e-2), KW)), FREE), ("U", "water too", np.log10(total(x, (3e-7, 1e-2, 1e-2), KW)), FREE),
             ("L", "acid and water", np.log10(total(x, (1e-6, 1e-2, 1e-9), KW)), FREE), ("bend", "a group loses H$^+$", -3 + np.log10(1e-4 / (1e-4 + h)), OUT))
    for j, (name, say, y, ink) in enumerate(cases):
        x0 = 1.0 + 3.23 * j
        at = axes(c, (x0, x0 + 2.75, 1.1, 5.0), (0, 14), (-10, 0), [0, 7, 14], [-8, -4, 0], "pH", "", ywords=None if j == 0 else ["", "", ""])
        curve(c, at, x, y, (-10, 0), ink, 2.0)
        words(c, x0 + 1.4, 5.95, name)
        words(c, x0 + 1.4, 5.5, say, "mutedtext")
        if j == 3:
            c.segment(at(4, -10), at(4, -3), color=GREY, width=0.7, dash="dashed")
            words(c, *at(6.4, -8.8), "p$K_\\mathrm{a}$ 4", "mutedtext", pos="right")
            c.segment(at(4.2, -8.8), at(6.1, -8.8), color=GREY, width=0.5)
    words(c, 0.2, 5.4, "$\\lg k$", pos="right")
    model(c, 13.4, 0.25)
