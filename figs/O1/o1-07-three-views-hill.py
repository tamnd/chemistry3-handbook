"""O1, Chapter 7, fig:hil-three-views-hill. The stick that glows, two particles that meet, and the line of the energy."""

from _o1_07 import HILL, WARM, tint, way

from chb.figlib import FULL, figure, particles

GAS = ((1.5, 7.6), (8.0, 7.7), (1.6, 2.4), (8.0, 2.6), (5.0, 8.1))


@figure("o1-07-three-views-hill", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="One event in three views. What you see: a glow stick that shines in a glass of warm water. What the particles do: two particles meet hard and are "
            "joined for a moment, among others that pass by. What the symbols say: a line of energy that rises over a hill and falls to a lower place, with "
            "a point on its top.")
def views(see, do, symbols):
    particles.three_views(see, do, symbols, height=9.0)
    for n in range(6, 0, -1):
        see.rounded_rect(4.6 - 0.3 * n, 2.4 - 0.3 * n, 5.4 + 0.3 * n, 7.2 + 0.3 * n, 0.35 + 0.3 * n, color=None, fill=tint("#D4E93A", 0.35 + 0.09 * n))
    see.rounded_rect(4.6, 2.4, 5.4, 7.2, 0.38, color="#4D7C0F", width=0.8, fill="#D4E93A")
    see.path([(2.4, 7.4), (2.8, 1.8), (7.2, 1.8), (7.6, 7.4)], color="muted", width=1.2)
    see.segment((2.55, 5.6), (7.45, 5.6), color="muted", width=0.6)
    see.text((5, 0.8), "a stick in warm water", size="small", color="mutedtext")
    for x, y in GAS:
        do.circle((x, y), 0.55, color="muted", fill="#E5E7EB", width=0.7)
        do.arrow((x + 0.75, y + 0.2), (x + 1.35, y + 0.45), color="muted", width=0.7)
    for n, (x, ink) in enumerate(((4.15, "#1D4ED8"), (5.85, "#B45309"))):
        do.circle((x, 5.0), 1.0, color=ink, fill=tint(ink, 0.65), width=1.0)
        s = -1 if n == 0 else 1
        do.arrow((x + 2.4 * s, 5.0), (x + 1.25 * s, 5.0), color=ink, width=1.3)
    for a, b in (((4.7, 6.3), (4.55, 6.9)), ((5.0, 6.4), (5.0, 7.05)), ((5.3, 6.3), (5.45, 6.9)), ((4.7, 3.7), (4.55, 3.1)), ((5.0, 3.6), (5.0, 2.95)), ((5.3, 3.7), (5.45, 3.1))):
        do.segment(a, b, color=WARM, width=1.0)
    do.text((5, 0.8), "two of them meet hard", size="small", color="mutedtext")
    symbols.arrow((1.2, 2.0), (9.3, 2.0), color="ink", width=0.7)
    symbols.arrow((1.2, 2.0), (1.2, 8.3), color="ink", width=0.7)
    way(symbols, (2.3, 5.0, 8.1), (4.3, 7.1, 2.8), half=0.6, colour=HILL, width=1.8)
    symbols.circle((5.0, 7.1), 0.28, color=WARM, fill=tint(WARM, 0.4), width=1.0)
    symbols.text((1.5, 8.1), "energy", pos="right", gap=2, size="small")
    symbols.text((5, 0.8), "progress", size="small", color="mutedtext")
