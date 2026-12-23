"""P3, Chapter 5, fig:low-reaction-bars. The entropy before and after the ammonia reaction."""

from _p3_05 import ENTROPY, MATTER, NITROGEN, page, physics, rect, tint, words

from chb.figlib import FULL, figure

N2, H2, NH3 = 191.609, 130.680, 192.77


@figure("p3-05-reaction-entropy-bars", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Two bars. Before: one mole of nitrogen with 191.6 and three moles of hydrogen with 392.0, together 583.6. After: two moles of ammonia with 385.5. The second bar is shorter by 198.1.")
def bars(c):
    page(c, FULL, 2.0)
    f = physics.Frame(c, (0, 620), (0, 1), box=(1.6, 1.15, 13.0, 4.8))
    f.axes("", "", "", "", xticks=(0, 100, 200, 300, 400, 500, 600), yticks=())
    before, after = N2 + 3 * H2, 2 * NH3
    assert (round(before, 1), round(after, 1), round(after - before, 1)) == (583.6, 385.5, -198.1)
    x0, a, b, d = (f(v, 0)[0] for v in (0, N2, before, after))
    rect(c, x0, 3.4, a, 4.4, tint(NITROGEN, 0.6), "ink", 0.8)
    for k in range(3):
        rect(c, f(N2 + k * H2, 0)[0], 3.4, f(N2 + k * H2 + H2, 0)[0], 4.4, tint(MATTER, 0.65), "ink", 0.8)
        words(c, f(N2 + (k + 0.5) * H2, 0)[0], 3.9, r"$\mathrm{H_2}$ \strut 130.7")
    words(c, (x0 + a) / 2, 3.9, r"$\mathrm{N_2}$ \strut 191.6")
    for k in range(2):
        rect(c, f(k * NH3, 0)[0], 1.6, f((k + 1) * NH3, 0)[0], 2.6, tint(ENTROPY, 0.7), "ink", 0.8)
        words(c, f((k + 0.5) * NH3, 0)[0], 2.1, r"$\mathrm{NH_3}$ \strut 192.8")
    c.segment((b, 1.6), (b, 3.4), color="muted", width=0.8, dash="dashed")
    c.arrow((b, 2.1), (d, 2.1), color=ENTROPY, width=1.6)
    words(c, (b + d) / 2, 2.5, "$-198.1$", ENTROPY)
    words(c, x0 - 0.15, 3.9, "before", pos="left")
    words(c, x0 - 0.15, 2.1, "after", pos="left")
    words(c, 7.3, 0.35, "entropy in J/K")
