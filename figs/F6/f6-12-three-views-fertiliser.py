"""F6, Chapter 12, fig:brd-three-views. Two strips of wheat, the ions at a root, and the numbers."""

from _f6_12 import (
    FIELD,
    FULL,
    GREY,
    INK,
    SOIL,
    SOURCE,
    box,
    dot,
    figure,
    math,
    page,
    say,
    stand,
    tint,
)

NITRATE, SODIUM, WATER = "#1D4ED8", "#7C3AED", "#BFDDF0"
IONS = ((4.95, 3.9, 20), (5.35, 2.35, 70), (8.35, 3.75, 100), (8.0, 2.2, 45), (5.15, 1.3, 5))
OTHERS = ((4.75, 3.05), (8.55, 2.95), (5.75, 1.55), (8.45, 1.45))


@figure("f6-12-three-views-fertiliser", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three frames. What you see: two strips of wheat, the left one thin with 5 ears, the right one thick with 15. What the particles do: a root in wet ground with five nitrate ions, each one nitrogen with three oxygens, and four sodium ions; an arrow leads one nitrate into the root. "
            "What the numbers say: 5 hundredweight of NaNO3 on an acre, 11.9 bushels become 36.4.")
def views(c):
    page(c, FULL, 2.4)
    for x0, x1, words in ((0.05, 4.2, "(a) What you see"), (4.45, 9.0, "(b) What the particles do"), (9.25, 13.4, "(c) What the numbers say")):
        c.rounded_rect(x0, 0.05, x1, 5.3, 0.15, color=GREY, width=0.8, fill="white")
        say(c, (x0 + x1) / 2, 5.72, words, size="small")
    stand(c, 0.25, 2.0, 1.4, 5, 2.4)
    stand(c, 2.2, 3.88, 1.4, 15, 2.4)
    say(c, 1.12, 0.7, "without")
    say(c, 3.12, 0.7, "with", color=FIELD)
    # the ground and the root
    c.polygon([(4.6, 0.95), (8.85, 0.95), (8.85, 4.4), (4.6, 4.4)], color=None, fill=tint(WATER, 0.55))
    c.segment((4.6, 4.4), (8.85, 4.4), color=SOIL, width=1.4)
    c.polygon([(6.5, 5.15), (7.0, 5.15), (7.05, 3.2), (6.82, 1.35), (6.66, 1.35), (6.42, 3.2)], color=SOIL, fill="#EFE3CF", width=1.1)
    for y, d in ((3.7, 1), (3.3, -1), (2.7, 1), (2.3, -1)):
        c.path([(6.74 + 0.28 * d, y), (6.74 + 0.7 * d, y - 0.14), (6.74 + 0.95 * d, y - 0.34)], color=SOIL, width=1.3)
    for x, y, turn in IONS:
        for k in range(3):
            a = math.radians(turn + 120 * k)
            c.circle((x + 0.21 * math.cos(a), y + 0.21 * math.sin(a)), 0.15, n=30, color=INK, fill=tint("#DC2626", 0.35), width=0.6)
        c.circle((x, y), 0.14, n=30, color=INK, fill=tint(NITRATE, 0.25), width=0.6)
    for p in OTHERS:
        c.circle(p, 0.15, n=30, color=INK, fill=tint(SODIUM, 0.55), width=0.6)
    c.path([(5.75, 2.5), (6.35, 2.75)], color=NITRATE, width=1.4, arrow="->")
    c.circle((4.95, 0.5), 0.14, n=30, color=INK, fill=tint(SODIUM, 0.55), width=0.6)
    say(c, 5.17, 0.5, "$\\mathrm{Na^+}$", pos="right")
    for k in range(3):
        a = math.radians(90 + 120 * k)
        c.circle((6.35 + 0.17 * math.cos(a), 0.5 + 0.17 * math.sin(a)), 0.13, n=30, color=INK, fill=tint("#DC2626", 0.35), width=0.6)
    c.circle((6.35, 0.5), 0.12, n=30, color=INK, fill=tint(NITRATE, 0.25), width=0.6)
    say(c, 6.75, 0.5, "nitrate ion", pos="right")
    x = 11.32
    say(c, x, 4.75, "on one acre", color=GREY)
    say(c, x, 4.2, "5 cwt of" + " $\\mathrm{NaNO_3}$", size="small")
    c.path([(x, 3.85), (x, 3.3)], color=GREY, width=1.3, arrow="->")
    box(c, 9.7, 2.35, 12.95, 3.2, SOURCE, "white", 1.0)
    dot(c, 9.98, 2.78, "source")
    say(c, x + 0.1, 2.78, "$11.9 \\rightarrow 36.4$ bushels", size="small")
    say(c, x, 1.75, ["nitrogen on the field:", "? kg", "nitrogen in the grain:", "? kg"], color=INK, lead=0.4)
