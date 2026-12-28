"""O3, Chapter 14: lower the middle."""

from _o3_14 import HELPS, middle
from _o3_14_draw import FULL, page, A, B, curve, GREY, lines, model, np, rise, words, figure


@figure("o3-14-lower-the-middle", size=(FULL, 2.3), aspect="auto", kind="energy-profile",
        alt="Four small graphs in a row. In the first the middle is a pass of 8 kJ/mol between two valleys, in the second a "
            "pass of 2 kJ/mol, in the third the floor is flat, and in the fourth the middle is a valley, 20 kJ/mol deep.")
def lower_the_middle(c):
    page(c, FULL, 2.3)
    u = np.linspace(-1.75, 1.75, 141)
    for k, (help_, say) in enumerate(zip(HELPS, (["a pass", "8 kJ/mol high"], ["a pass", "2 kJ/mol high"], ["flat"], ["a valley", "20 kJ/mol deep"]), strict=True)):
        x = 0.2 + 3.32 * k
        at = lambda p, e, x=x: (x + (p + 1.75) / 3.5 * 3.0, 2.1 + e / 15)
        c.path([(x, 5.55), (x, 1.75), (x + 3.0, 1.75)], color="ink", width=0.7)
        ink = A if help_ < 100 else B if help_ > 100 else GREY
        low = float(middle(u, help_).min())
        if help_ > 100:
            c.segment(at(-1, 20), at(1, 20), color=GREY, width=0.8, dash="dotted")
            rise(c, at(0, 0)[0], at(0, 1)[1], at(0, 20)[1], "20", GREY)
        curve(c, at, u, middle(u, help_) - low, (-1, 50), ink, 1.9, "solid" if help_ < 100 else "dashed" if help_ > 100 else "solid")
        c.circle(at(0, float(middle(0.0, help_)) - low), 0.1, fill=ink, color=ink, width=0.5, layer=6)
        for p, t in ((-1, "C1"), (1, "C2")):
            words(c, at(p, 0)[0], 1.48, t, "mutedtext")
        lines(c, x + 1.5, 0.7, say, ink)
    words(c, 0.35, 5.6, "energy", pos="right")
    model(c, 13.3, 5.6)
