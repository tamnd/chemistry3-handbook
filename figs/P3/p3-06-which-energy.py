"""P3, Chapter 6, fig:gib-which-energy. Four vessels: does heat pass, and does the wall give way?"""

from _p3_06 import COLD, ENTROPY, FREE, GREY, HEAT, STOCK, WATER, cylinder, page, say, tint

from chb.figlib import FULL, figure

H = 3.4
CASES = {(0, 0): ("$U$ and $V$", "$S$ rises"), (0, 1): ("$H$ and $p$", "$S$ rises"), (1, 0): ("$T$ and $V$", "$A$ falls"), (1, 1): ("$T$ and $p$", "$G$ falls")}


def vessel(c, x, y, heat, wall):
    """A vessel with its floor at y: thick grey walls keep the heat in, a bath takes it; a piston or a screwed lid."""
    if heat:
        c.rounded_rect(x - 1.25, y - 0.4, x + 1.25, y + 1.75, 0.1, color=COLD, width=0.7, fill=tint(COLD, 0.82))
        for s in (-1, 1):
            c.arrow((x + s * 0.55, y + 0.35), (x + s * 1.1, y + 0.35), color=HEAT, width=1.2, both=True)
    cylinder(c, x, y, 1.5, 1.9, 1.2 if wall else 1.72, gas=WATER, k=0.82, sleeve=not heat)
    if not wall:
        c.polygon([(x - 0.98, y + 1.72), (x + 0.98, y + 1.72), (x + 0.98, y + 2.02), (x - 0.98, y + 2.02)], fill=tint(STOCK, 0.35), color=STOCK, width=0.9)
        for s in (-1, 1):
            c.circle((x + s * 0.78, y + 1.87), 0.09, color=STOCK, fill="white", width=0.8)
    else:
        c.arrow((x, y + 1.45), (x, y + 2.15), color=GREY, width=1.2, both=True)


@figure("p3-06-which-energy", size=(FULL, H), kind="drawing",
        alt="Four vessels in two rows. Upper row, no heat passes: a rigid vessel, U and V are held and S rises; a vessel with a piston, H and p are held and S rises. Lower row, in a bath: a rigid vessel, T and V are "
            "held and A falls; a vessel with a piston, T and p are held and G falls.")
def walls(c):
    page(c, FULL, H)
    say(c, 5.05, 8.2, "the wall stands", "mutedtext")
    say(c, 10.6, 8.2, "the wall gives way", "mutedtext")
    for heat, y in ((0, 5.25), (1, 1.3)):
        say(c, 0.0, y + 1.1, "heat passes" if heat else "no heat", HEAT if heat else "mutedtext", "right", gap=0)
        say(c, 0.0, y + 0.65, "from a bath" if heat else "passes", HEAT if heat else "mutedtext", "right", gap=0)
        for wall, x in ((0, 4.0), (1, 9.4)):
            vessel(c, x, y, heat, wall)
            held, falls = CASES[heat, wall]
            say(c, x + 1.5, y + 1.6, "held:", "mutedtext", "right", gap=0)
            say(c, x + 1.5, y + 1.1, held, "ink", "right", gap=0)
            say(c, x + 1.5, y + 0.35, falls, FREE if heat else ENTROPY, "right", gap=0, size="large")
    c.segment((0, 4.4), (13.4, 4.4), color=GREY, width=0.4)
