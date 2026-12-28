"""T4, Chapter 10, fig:ole-bulky-helpers. Two large helpers at the metal and a narrow place: the chain bound at its end, and at its middle."""

from _t4_10 import FULL, GREY, METAL, RIGHT, WRONG, bead, figure, hook, cross, math, page, says, tint, words

H = 2.95


def helper(c, x, y, a):
    """A phosphorus atom with a large group behind it, in the direction a."""
    u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
    p = [(x + 2.15 * u + (1.12 + 0.1 * math.cos(6 * t)) * math.cos(t), y + 2.15 * v + (1.12 + 0.1 * math.cos(6 * t)) * math.sin(t)) for t in (k * math.pi / 45 for k in range(90))]
    c.polygon(p, fill=tint(GREY, 0.75), color=GREY, width=1.0)
    c.segment((x, y), (x + 0.95 * u, y + 0.95 * v), color="ink", width=1.8)
    c.circle((x + 0.95 * u, y + 0.95 * v), 0.25, n=36, fill=tint("#B45309", 0.5), color="#B45309", width=0.9, layer=3)
    c.text((x + 0.95 * u, y + 0.95 * v), "P", pos="center", gap=0)


@figure("t4-10-bulky-helpers", size=(FULL, H), kind="drawing",
        alt="Two panels. In each one a rhodium atom has two large helpers on its left and right, with a narrow place above it. Left a chain bound at its end stands "
            "upright in the narrow place. Right a chain bound at its middle has a carbon atom on each side, and both push into the helpers.")
def views(c):
    page(c, FULL, H)
    for k, name in enumerate(("bound at its end", "bound at its middle")):
        x, y = 3.4 + 6.7 * k, 2.6
        for a in (25, 155):
            helper(c, x, y, a)
        c.circle((x, y), 0.42, n=40, fill=tint(METAL, 0.55), color=METAL, width=1.1, layer=3)
        c.text((x, y), "Rh", pos="center", gap=0)
        chain = [(x, y + 0.42), (x, y + 1.15), (x + 0.38, y + 1.85), (x - 0.02, y + 2.55)] if k == 0 else [(x - 0.95, y + 1.65), (x, y + 1.15), (x + 0.95, y + 1.65)]
        c.segment((x, y + 0.42), (x, y + 1.15), color="ink", width=1.8)
        c.path(chain[1:] if k == 0 else chain, color="ink", width=1.8)
        for px, py in (chain[1:] if k == 0 else chain):
            bead(c, px, py, 0.24, "#3F3F46", 0.45)
        if k:
            for s in (-1, 1):
                for a in (-30, 10, 50):
                    m = math.radians(90 - s * (90 - a) + (0 if s > 0 else 0))
                    c.segment((x + 0.95 * s + 0.32 * math.cos(m), y + 1.65 + 0.32 * math.sin(m)), (x + 0.95 * s + 0.5 * math.cos(m), y + 1.65 + 0.5 * math.sin(m)), color=WRONG, width=1.6)
        words(c, x, 6.95, name, colour=WRONG if k else RIGHT)
        (cross if k else hook)(c, x - 1.9, 6.95)
        words(c, x, 1.45, ["pushes against the helpers"] if k else ["fits in the narrow place"], colour=WRONG if k else RIGHT)
    says(c, 13.2, 0.35, "drawn as an idea, not a computed shape")
