"""O3, Chapter 12: lab box and string."""

from _o3_12_draw import FULL, page, ACID, FREE, GREY, lines, math, np, tint, words, figure


@figure("o3-12-lab-box-and-string", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three steps. First, two balls with a diameter of 4, one with patches of hooks and one with patches of loops. "
            "Second, the two balls tied by a string whose ends sit under a patch of each ball. Third, a closed box of 30 by "
            "18 seen from above with the two balls inside.")
def lab_box_and_string(c):
    page(c, FULL, 2.7)
    def ball(x, y, r, ink, name=""):
        c.circle((x, y), r, fill="#FFF7ED", color=GREY, width=1.0, layer=3)
        for a in range(0, 360, 60):
            u, v = 0.68 * r * math.cos(math.radians(a + 20)), 0.68 * r * math.sin(math.radians(a + 20))
            w = 0.19 * r
            c.polygon([(x + u - w, y + v - w), (x + u + w, y + v - w), (x + u + w, y + v + w), (x + u - w, y + v + w)], fill=tint(ink, 0.45), color=ink, width=0.6, layer=4)
        c.polygon([(x - 0.19 * r, y - 0.19 * r), (x + 0.19 * r, y - 0.19 * r), (x + 0.19 * r, y + 0.19 * r), (x - 0.19 * r, y + 0.19 * r)], fill=tint(ink, 0.45), color=ink, width=0.6, layer=4)
    for x, t in ((2.0, "1"), (6.7, "2"), (11.3, "3")):
        words(c, x, 6.45, t, ACID)
    ball(1.1, 4.1, 0.75, ACID)
    ball(3.0, 4.1, 0.75, FREE)
    words(c, 1.1, 5.2, "hooks", ACID)
    words(c, 3.0, 5.2, "loops", FREE)
    c.arrow((2.25, 3.0), (3.75, 3.0), color="ink", width=0.8, both=True)
    words(c, 3.0, 2.65, "4")
    t = np.linspace(0, 1, 50)
    c.path([(5.95 + 1.6 * u, 4.1 + 0.18 * math.sin(4 * math.pi * u)) for u in t], color="#8A6A2B", width=1.8, layer=2)
    ball(5.6, 4.1, 0.75, ACID)
    ball(7.9, 4.1, 0.75, FREE)
    c.arrow((6.38, 3.0), (7.12, 3.0), color="ink", width=0.8, both=True)
    lines(c, 6.75, 2.3, ["free string:", "2, 5 or 10"])
    x0, y0, k = 9.5, 2.9, 0.123
    c.polygon([(x0, y0), (x0 + 30 * k, y0), (x0 + 30 * k, y0 + 18 * k), (x0, y0 + 18 * k)], fill="#F5EBDD", color="#8A6A2B", width=1.4, layer=1)
    ball(x0 + 0.33, y0 + 0.33, 2 * k, ACID)
    ball(x0 + 30 * k - 0.33, y0 + 18 * k - 0.33, 2 * k, FREE)
    words(c, x0 + 15 * k, 2.55, "30")
    words(c, x0 + 30 * k + 0.15, y0 + 9 * k, "18", pos="right")
    lines(c, 2.05, 0.75, ["stick the patches", "on whole balls"], "mutedtext")
    lines(c, 6.75, 0.75, ["one end under a", "patch of each ball"], "mutedtext")
    lines(c, 11.35, 0.75, ["close, tip once,", "open and look"], "mutedtext")
