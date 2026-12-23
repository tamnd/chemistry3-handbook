"""A2, Chapter 7, fig:shi-not-rested. The areas after a long and a short pause, computed with invented times of rest."""

from _a2_07 import ALIEN, FULL, PROTON, STRUT, Sheet, axes, figure, np, page, share


@figure("a2-07-not-rested", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="On the left two curves climb towards 1 with time: the CH3 protons reach 0.90 after 3.5 seconds and the ring protons 0.69. On the "
            "right two sheets: with a pause of 20 seconds the areas are 4.0 and 6.0, and with 3.5 seconds they are 2.8 and 5.4.")
def not_rested(c):
    page(c, FULL, 3.0)
    quick, slow = 1.5, 3.0
    assert round(4 * share(3.5, slow), 1) == 2.8 and round(6 * share(3.5, quick), 1) == 5.4 and share(20, slow) > 0.998
    at = axes(c, (0.95, 6.3, 1.2, 6.7), (0, 12), (0, 1.1), (0, 4, 8, 12), (0, 0.5, 1), "pause in s", "share of the full area", ydigits=1)
    t = np.linspace(0, 12, 120)
    for t1, ink in ((quick, PROTON), (slow, ALIEN)):
        c.path([at(u, share(u, t1)) for u in t], color=ink, width=1.8)
        c.circle(at(3.5, share(3.5, t1)), 0.1, color=ink, fill=ink)
    c.segment(at(3.5, 0), at(3.5, 1.05), color="muted", width=0.8, dash="dashed")
    c.text(at(3.7, 0.08), STRUT + "3.5 s", color="mutedtext", pos="right", gap=0)
    c.text(at(5.4, 1.06), STRUT + "CH$_{3}$", color=PROTON)
    c.text(at(6.6, 0.76), STRUT + "ring", color=ALIEN)
    for y0, pause, words in ((4.45, 20, "pause of 20 s"), (1.2, 3.5, "pause of 3.5 s")):
        s = Sheet(c, (7.4, 13.1, y0, y0 + 2.4), 9, 0, "proton", (8, 6, 4, 2, 0), "shift in ppm" if pause < 9 else "", mark=False)
        for v, n, t1, ink in ((7.07, 4, slow, ALIEN), (2.31, 6, quick, PROTON)):
            a = n * share(pause, t1)
            x = np.linspace(-0.9, 0.9, 181)
            c.path([(s.x(v + u), s.y(0.115 * a * 0.0081 / (u * u + 0.0081))) for u in x], color=ink, width=1.3)
            s.name(v, 0.115 * a, f"{a:.1f}")
        c.text((s.x(4.7), y0 + 2.15), STRUT + words, color="mutedtext")
