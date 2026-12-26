"""M1, Chapter 13, fig:hrd-error-one-melting-point. The wrong and the right picture of the volume of polystyrene."""

from _m1_13 import COLD, GREY, LOOSE, cross, graph, hook, page, words

from chb.figlib import FULL, figure


@figure("m1-13-error-one-melting-point", size=(FULL, 2.5), kind="graph",
        alt="Two sketches of the volume of polystyrene against the temperature. Left, with a cross: a jump upwards at one temperature. Right, with a hook: no jump, but a kink at 95 degrees Celsius with a steeper line above it.")
def one_point(c):
    page(c, FULL, 2.5)
    for x, good in ((0.9, False), (7.6, True)):
        f = graph(c, (0, 180), (0, 10), (x, 1.25, x + 5.6, 5.2), [95] if good else [], [], "temperature", "volume", xl=[""] if good else [], down=0.85 if good else 0.45, grid=False)
        if good:
            c.path([f(5, 2.5), f(95, 4.2), f(175, 8.6)], color=LOOSE, width=2.0)
            c.segment(f(95, 0), f(95, 4.2), color=GREY, width=0.9, dash="dashed")
            words(c, f(95, 0)[0], 0.88, "95 °C", COLD)
            hook(c, x + 1.0, 4.6, 0.26)
            words(c, *f(56, 5.1), "stiff", "mutedtext")
            words(c, *f(140, 4.4), "soft", "mutedtext")
        else:
            c.path([f(5, 2.5), f(95, 4.2), f(95, 7.2), f(175, 8.7)], color=LOOSE, width=2.0)
            cross(c, x + 1.0, 4.6, 0.22)
            words(c, *f(56, 5.1), "solid", "mutedtext")
            words(c, *f(140, 5.6), "liquid", "mutedtext")
