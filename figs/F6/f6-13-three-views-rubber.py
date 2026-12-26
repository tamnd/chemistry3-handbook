"""F6, Chapter 13, fig:nmt-three-views. Rubber: what you see, what is there in the mind of Staudinger, what we write."""

from _f6_13 import FULL, GREY, INK, PIECE, STRUT, bold, box, chain, figure, math, page, say, smooth, tint, wander


@figure("f6-13-three-views-rubber", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="Three fields. What you see: a rubber band. What Staudinger thinks is there: five tangled chains of beads. What we write: the piece C H 2, C with C H 3, double bond, C H, C H 2 in brackets, with an n outside.")
def views(c):
    page(c, FULL, 2.0)
    for k, name in enumerate(("what you see", "what he thinks is there", "what we write")):
        x = 0.05 + 4.53 * k
        box(c, x, 0.1, x + 4.3, 4.3, GREY, "white", 0.8)
        say(c, x + 2.15, 4.7, bold(name), size="small")
    ell = lambda a, b: [(2.2 + a * math.cos(t) + 0.12 * math.sin(3 * t), 2.2 + b * math.sin(t) + 0.1 * math.sin(2 * t)) for t in (2 * math.pi * k / 60 for k in range(60))]
    c.path(ell(1.55, 1.15), closed=True, color=INK, width=8.5)
    c.path(ell(1.55, 1.15), closed=True, color=tint(PIECE, 0.35), width=6.5)
    for k in range(5):
        chain(c, smooth(wander(70 + k, (4.85, 0.4, 8.6, 4.0), 34, 0.28), 2), PIECE if k else INK, 1.4, 0.055, every=2)
    x, y = 9.95, 2.35
    c.text((x + 1.38, y), STRUT + r"$\mathrm{CH_2\!-\!C\!=\!CH\!-\!CH_2}$", gap=0)
    c.segment((x + 0.93, y + 0.27), (x + 0.93, y + 0.62), color=INK, width=1.0)
    c.text((x + 1.12, y + 0.85), STRUT + r"$\mathrm{CH_3}$", gap=0)
    for u, d in ((x - 0.18, 1), (x + 2.95, -1)):
        c.path([(u + 0.15 * d, y + 1.15), (u, y + 1.15), (u, y - 0.45), (u + 0.15 * d, y - 0.45)], color=INK, width=1.2)
        c.segment((u - 0.32 * d, y), (u + 0.12 * d, y), color=INK, width=1.0)
    c.text((x + 3.1, y - 0.6), "$n$", gap=0)
    say(c, 11.25, 0.85, ["one piece, and how often", "it stands in the chain"], color=GREY)
