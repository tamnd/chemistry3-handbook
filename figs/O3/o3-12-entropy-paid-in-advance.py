"""O3, Chapter 12: entropy paid in advance."""

from _o3_12_draw import FULL, page, ACID, CENTRE, GREY, math, model, np, OUT, rise, words, figure


@figure("o3-12-entropy-paid-in-advance", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="Two energy profiles that start at the same height. The free pair has to climb 100 kilojoules per mole, the held "
            "pair only 54. A bracket between the two passes shows the 46 kilojoules per mole of entropy that were paid "
            "before.")
def entropy_paid_in_advance(c):
    page(c, FULL, 2.75)
    x = np.linspace(0, 1, 121)
    for j, (top, title, ink) in enumerate(((100, "free pair", OUT), (54.4, "held pair", CENTRE))):
        x0 = 0.9 + 5.3 * j
        y = lambda e: 1.35 + 0.041 * e
        c.path([(x0, 6.2), (x0, 0.75), (x0 + 4.5, 0.75)], color="ink", width=0.7)
        c.path([(x0 + 0.3 + 3.9 * u, y(top * math.sin(math.pi * min(u / 0.55, 1) / 2) ** 2 if u < 0.55 else -8 + (top + 8) * math.cos(math.pi * (u - 0.55) / 0.9) ** 2)) for u in x], color=ink, width=2.0)
        p = x0 + 0.3 + 3.9 * 0.55
        c.segment((x0 + 0.3, y(0)), (p + 0.2, y(0)), color=GREY, width=0.7, dash="dotted")
        rise(c, p, y(0) + 0.03, y(top) - 0.05, f"{top:.0f}", ink)
        words(c, x0 + 2.4, 0.4, title, ink)
    c.segment((0.9 + 0.3 + 2.145, 1.35 + 4.1), (11.2, 5.45), color=GREY, width=0.8, dash="dashed")
    c.segment((6.2 + 0.3 + 2.145, 1.35 + 0.041 * 54.4), (11.2, 1.35 + 0.041 * 54.4), color=GREY, width=0.8, dash="dashed")
    rise(c, 11.0, 1.35 + 0.041 * 54.4 + 0.03, 5.42, "46: entropy", ACID)
    words(c, 11.12, 4.05, "paid before", ACID, pos="right")
    words(c, 1.0, 6.45, "energy in kJ/mol", "mutedtext", pos="right")
    model(c, 13.4, 0.4)
