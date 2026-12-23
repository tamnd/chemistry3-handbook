"""P4, Chapter 7, fig:hit-three-views. A meeting as a jar of gas, as two balls with an energy along the line, and as the exponential."""

from _p4_07 import FULL, INK, ONE, OTHER, READY, SMALL, WATER, area, ball, frame, math, np, page, text, tint

from chb.figlib import FILL, figure

H = 2.45


@figure("p4-07-three-views-meeting", size=(FULL, H), kind="three-views",
        alt="Three pictures side by side. What you see: a closed jar of clear gas in which nothing happens. What the particles do: two balls touch, and the velocity of one is split into a part "
            "along the line between the centres and a part across it. What the symbols say: the curve of the energy along the line, with the part above the threshold E zero filled.")
def views(c):
    page(c, FULL, H)
    for x, words in ((1.85, "what you see"), (6.4, "what the particles do"), (11.3, "what the symbols say")):
        text(c, x, 5.9, words)
    # the jar
    c.rounded_rect(0.75, 0.95, 2.95, 4.5, 0.3, color=None, fill=tint(WATER, 0.94), layer=FILL)
    c.rounded_rect(0.75, 0.95, 2.95, 4.5, 0.3, color="ink", width=1.1)
    c.path([(0.95, 4.5), (0.95, 5.05), (2.75, 5.05), (2.75, 4.5)], closed=True, width=1.0, fill=tint("ink", 0.8))
    c.segment((1.05, 1.5), (1.05, 3.9), color="white", width=2.4)
    text(c, 1.85, 0.45, "a clear gas", "muted", size=SMALL)
    # two balls at the touch: the flying one comes from the left
    c.rounded_rect(4.05, 0.95, 8.75, 5.35, 0.15, color="muted", width=0.6)
    r, a = 0.72, math.radians(32)
    p, q = (5.95, 2.75), (5.95 + 2 * r * math.cos(a), 2.75 + 2 * r * math.sin(a))
    ball(c, *q, r, OTHER, centre=True)
    ball(c, *p, r, ONE, centre=True)
    u = np.array([math.cos(a), math.sin(a)])
    c.segment(tuple(np.array(p) - 1.55 * u), tuple(np.array(q) + 1.25 * u), color="muted", width=0.7, dash="dashed")
    v = 1.75
    c.arrow((p[0] - v, p[1]), p, color=INK, width=1.4)
    along = v * math.cos(a)
    c.arrow(tuple(np.array(p) - along * u), p, color=READY, width=1.8)
    c.segment((p[0] - v, p[1]), tuple(np.array(p) - along * u), color="muted", width=0.7, dash="dotted")
    text(c, 4.62, 3.02, "speed", INK, size=SMALL)
    text(c, 5.85, 1.4, "the part along the line", READY, size=SMALL)
    text(c, 7.2, 4.98, "line of the centres", "muted", size=SMALL)
    text(c, 6.4, 0.45, "one of many meetings", "muted", size=SMALL)
    # the symbols
    f = frame(c, (0, 5), (0, 1), (9.75, 1.35, 13.0, 4.2))
    area(c, f, [(2, 0), *[(y, math.exp(-y)) for y in np.linspace(2, 5, 40)], (5, 0)], READY, 0.45)
    c.arrow(f(0, 0), (13.25, 1.35), width=0.8)
    c.arrow(f(0, 0), (9.75, 4.55), width=0.8)
    f.curve(lambda y: math.exp(-y), 0, 5, color=INK, width=1.6)
    c.segment(f(2, 0), f(2, 0.45), color=READY, width=1.0, dash="dashed")
    text(c, *f(2, 0.45), r"$E_0$", READY, "above", gap=2)
    text(c, 13.2, 0.95, "energy along the line", "muted", "left", gap=0, size=SMALL)
    text(c, 9.85, 4.85, "how often", "muted", "right", gap=0, size=SMALL)
    text(c, 11.3, 0.4, r"$k=\sigma\,\bar v_\mathrm{r}N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}$", INK)
