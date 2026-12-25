"""O3, Chapter 12: check general or specific."""

from _o3_12_draw import FULL, page, axes, computed, GREY, measured, model, MODELS, np, tag, words, figure


@figure("o3-12-check-general-or-specific", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three graphs of the rate constant against the acid, each with full points for ethanoic acid and open points for "
            "a stronger acid. In A all points lie on one flat line. In B both lines rise from one start, the open one more "
            "steeply. In C both rise a little and start at two different heights.")
def check_general_or_specific(c):
    page(c, FULL, 2.75)
    q = np.array([0.02, 0.04, 0.06, 0.08])
    cases = (("A", (1.5, 0.0), (1.5, 0.0)), ("B", (0.8, 9.0), (0.8, 21.0)), ("C", (1.0, 2.5), (1.7, 3.0)))
    for j, (name, weak, strong) in enumerate(cases):
        x0 = 1.15 + 4.35 * j
        at = axes(c, (x0, x0 + 3.55, 1.5, 5.7), (0, 0.1), (0, 3), [0, 0.04, 0.08], [0, 1, 2, 3], "[HA], mol/L", "", ywords=None if j == 0 else [""] * 4)
        for (s, b), full, dash in ((weak, True, "solid"), (strong, False, "dashed")):
            c.path([at(0, s), at(0.1, s + 0.1 * b)], color=MODELS[name], width=1.3, dash=dash)
            for u in q + (0 if name != "A" or full else 0.01):
                (measured if full else computed)(c, *at(u, s + b * u), colour=MODELS[name], r=0.09)
        tag(c, name, x0 + 1.8, 6.25)
    words(c, 0.2, 6.2, "$k_\\mathrm{obs}$", pos="right")
    measured(c, 0.4, 0.25, colour=GREY, r=0.09)
    words(c, 0.6, 0.25, "ethanoic acid", "mutedtext", pos="right")
    computed(c, 3.4, 0.25, colour=GREY, r=0.09)
    words(c, 3.6, 0.25, "a stronger acid", "mutedtext", pos="right")
    model(c, 13.4, 0.25)
