"""O3, Chapter 12: opening hall and rope."""

from _o3_12_draw import FULL, page, IN, math, model, np, OUT, person, two, words, figure


@figure("o3-12-opening-hall-and-rope", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two square halls of 20 metres seen from above. On the left two people walk on long broken ways far apart. On the "
            "right they stay close together, and a lens shows them tied with a rope of one metre.")
def opening_hall_and_rope(c):
    page(c, FULL, 2.95)
    halls = two(c, 0.25, 0.75, 13.09, 6.1, ("free", "tied with a rope of 1 m"), colour="#374151")
    walks = np.random.default_rng(5)
    for k, (x, y, w, h) in enumerate(halls):
        s = 5.7 / 20
        x0, y0 = x + (w - 5.7) / 2, y + 0.2
        c.polygon([(x0, y0), (x0 + 5.7, y0), (x0 + 5.7, y0 + 5.7), (x0, y0 + 5.7)], fill="#E5E7EB", color="#374151", width=1.0, layer=1)
        if k == 0:
            first = np.array([(0.6, 5.1), (1.7, 4.5), (1.2, 3.6), (2.3, 3.9), (2.9, 3.1), (2.0, 2.6), (1.3, 1.9), (0.8, 2.6), (0.7, 1.2), (1.6, 0.9)])
            second = np.array([(5.1, 0.7), (4.2, 1.1), (4.7, 2.0), (3.7, 1.8), (3.5, 0.8), (2.7, 1.5), (3.6, 2.7), (4.8, 3.2), (4.1, 4.2), (4.9, 5.0)])
            for q, ink in ((first, IN), (second, OUT)):
                q = q + (x0, y0)
                c.path(q, color=ink, width=0.9, dash="dashed", layer=2)
                c.arrow(q[-2], q[-1], color=ink, width=0.9)
                person(c, *q[0], -30 if ink == IN else 150, ink, 0.3)
            c.segment((x0, y - 0.25), (x0 + 5.7, y - 0.25), color="ink", width=0.8)
            for e in (0, 5.7):
                c.segment((x0 + e, y - 0.15), (x0 + e, y - 0.35), color="ink", width=0.8)
            words(c, x0 + 2.85, y - 0.52, "20 m")
        else:
            spot = np.array([x0 + 1.35, y0 + 1.35])
            c.circle(spot, 0.32, color="ink", width=0.8, layer=3)
            c.circle(spot + (-0.13, 0.05), 0.07, fill=IN, color=IN, width=0.4, layer=4)
            c.circle(spot + (0.13, -0.05), 0.07, fill=OUT, color=OUT, width=0.4, layer=4)
            lens = np.array([x0 + 3.6, y0 + 3.5])
            for a in (118, -28):
                u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
                c.segment(spot + 0.32 * u, lens + 1.95 * u, color="ink", width=0.6)
            c.circle(lens, 1.95, fill="white", color="ink", width=1.0, layer=3)
            t = np.linspace(0, 1, 30)
            p, q = lens + (-0.75, 0.5), lens + (0.85, -0.35)
            c.path([(1 - k) * p + k * q + (0, -1.5 * k * (1 - k) + 0.25 * math.sin(6.28 * k)) for k in t], color="#8A6A2B", width=1.8, layer=4)
            person(c, *p, 200, IN, 0.46)
            person(c, *q, 70, OUT, 0.46)
            words(c, lens[0], lens[1] - 1.2, "rope of 1 m", "#8A6A2B")
    model(c, 13.3, 0.4)
