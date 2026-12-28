"""T4, Chapter 9, fig:crk-summary-break-and-stop. The chapter in five pictures: start, chain, stop, sort, and back to the fire."""

from _t4_09 import FEED, FULL, GOOD, GREY, LINE, ROUND, SOOT, STEAM, arrow, bead, figure, math, page, run, small, tint, words

H = 2.35
NAMES = [("start", ["a C−C bond", "breaks"]), ("chain", ["one turn,", "one ethene"]), ("stop", ["cool it", "in time"]), ("sort", ["by boiling", "point"]), ("back", ["ethane", "goes round"])]


def arc(c, x, y, r, a, b, ink):
    pts = [(x + r * math.cos(math.radians(a + (b - a) * k / 24)), y + r * math.sin(math.radians(a + (b - a) * k / 24))) for k in range(25)]
    c.path(pts, color=ink, width=1.5, arrow="->")


@figure("t4-09-summary-break-and-stop", size=(FULL, H), kind="drawing",
        alt="Five small pictures. Start: two carbon beads fly apart. Chain: a wheel takes in ethane and gives ethene and hydrogen. Stop: the curve of "
            "ethene with a dotted line at its top. Sort: a column with ethene at the top and ethane at the bottom. Back: ethane goes round into the furnace.")
def views(c):
    page(c, FULL, H)
    for k, (name, what) in enumerate(NAMES):
        x = 0.2 + 2.62 * k
        c.rounded_rect(x, 1.5, x + 2.5, 5.0, 0.12, color=GREY, width=0.8)
        words(c, x + 1.25, 5.4, f"{k + 1}. {name}")
        words(c, x + 1.25, 0.85, what)
    y = 3.25
    for s in (-1, 1):
        bead(c, 1.45 + 0.42 * s, y, 0.24, FEED)
        c.point((1.45 + 0.42 * s - 0.33 * s, y + 0.3), color="ink", r=1.6)
        arrow(c, [(1.45 + 0.75 * s, y), (1.45 + 1.1 * s, y)], colour=FEED)
    x = 4.07
    arc(c, x, y, 0.62, 80, -80, GOOD)
    arc(c, x, y, 0.62, 260, 100, GOOD)
    small(c, x - 0.75, 4.45, "ethane", 0.13)
    small(c, x + 0.4, 4.45, "ethene", 0.13)
    small(c, x + 0.95, 4.45, "hydrogen", 0.15)
    words(c, x, y, "1 turn")
    rows = run(850, 1.0)
    x = 5.75
    c.path([(x, 4.5), (x, 2.0), (x + 2.05, 2.0)], color="ink", width=1.0)
    for j, ink in ((2, GOOD), (3, SOOT)):
        c.path([(x + 1.95 * r[0], 2.0 + 2.9 * r[j]) for r in rows[::40]], color=ink, width=1.8)
    c.path([(x + 1.95 * 0.226, 2.0), (x + 1.95 * 0.226, 4.6)], color=LINE, width=1.8, dash="dotted")
    x = 9.3
    c.rounded_rect(x - 0.3, 2.15, x + 0.3, 4.35, 0.2, fill=tint(STEAM, 0.8), color=STEAM, width=1.2)
    for v in (2.6, 2.9, 3.2, 3.5, 3.8):
        c.segment((x - 0.3, v), (x + 0.3, v), color=STEAM, width=0.6)
    arrow(c, [(x, 4.35), (x, 4.65), (x + 0.5, 4.65)], colour=GOOD)
    small(c, x + 0.8, 4.5, "ethene", 0.12)
    arrow(c, [(x, 2.15), (x, 1.85), (x + 0.5, 1.85)], colour=FEED)
    small(c, x + 0.8, 2.0, "ethane", 0.12)
    arrow(c, [(x - 0.95, 3.25), (x - 0.32, 3.25)])
    x = 11.93
    c.polygon([(x - 0.95, 2.9), (x - 0.15, 2.9), (x - 0.15, 3.8), (x - 0.95, 3.8)], fill=tint("#D9480F", 0.6), color="#8F5B00", width=1.1)
    c.path([(x - 0.7, 2.95), (x - 0.55, 3.55), (x - 0.4, 2.95)], color="#B91C1C", width=1.0)
    c.rounded_rect(x + 0.5, 2.5, x + 0.95, 4.2, 0.15, fill=tint(STEAM, 0.8), color=STEAM, width=1.1)
    arrow(c, [(x - 0.15, 3.35), (x + 0.48, 3.35)])
    arrow(c, [(x + 0.72, 2.5), (x + 0.72, 2.0), (x - 0.55, 2.0), (x - 0.55, 2.88)], "round", colour=ROUND)
    small(c, x + 0.05, 1.78, "ethane", 0.1)
