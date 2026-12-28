"""Blue salt in a mine, a drawing after the words of the papers: it lies beside layers that are rich in potassium."""

import random

from _m2_vac import *


@figure("m2-09-blue-salt-of-a-mine", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Left: a wall of a mine with pale layers of rock salt. Between them lies an orange layer that is rich in potassium, and beside it are blue patches in the salt. Right: a clear cube of salt with a blue zone that has no sharp shape. The words under the cube say: in the blue, grains of sodium metal, 2.5 to 3 nanometres.")
def mine(c):
    page(c, FULL, 2.5)
    rnd = random.Random(4)
    rows = ((0.75, 1.75, "#94A3B8", 0.72), (1.75, 2.85, "#94A3B8", 0.84), (2.85, 3.55, "#C2410C", 0.6), (3.55, 4.65, "#94A3B8", 0.84), (4.65, 5.6, "#94A3B8", 0.72))
    def edge(v, k):
        return v + 0.09 * math.sin(1.1 * k + 3 * v)
    for a, b, ink, f in rows:
        c.polygon([(0.4 + 0.35 * k, edge(a, k)) for k in range(17)] + [(0.4 + 0.35 * k, edge(b, k)) for k in range(16, -1, -1)], fill=tint(ink, f), color=tint(ink, 0.25), width=0.8)
    for x, y, r in ((1.35, 2.45, 0.26), (2.75, 2.4, 0.3), (4.6, 2.5, 0.22), (2.0, 3.98, 0.27), (3.7, 4.0, 0.3), (5.3, 3.95, 0.2)):
        c.polygon([(x + r * (0.75 + 0.45 * rnd.random()) * math.cos(t * math.pi / 5) * 1.5, y + r * (0.75 + 0.45 * rnd.random()) * math.sin(t * math.pi / 5)) for t in range(10)], fill="#1D4ED8", color="#1E3A8A", width=0.7)
    words(c, 6.2, 3.2, "much potassium", "right", AMBER)
    words(c, 6.2, 5.1, "rock salt", "right", "mutedtext")
    words(c, 6.2, 2.35, "blue salt", "right", "#1D4ED8")
    salt_cube(c, 9.75, 1.3, 2.3, "#64748B", 0.86)
    c.polygon([(10.0 + 0.0, 1.6), (10.7, 1.45), (11.6, 1.75), (11.85, 2.5), (11.5, 3.1), (10.8, 2.8), (10.3, 3.05), (9.95, 2.3)], fill=tint("#1D4ED8", 0.35), color=tint("#1D4ED8", 0.2), width=0.7)
    words(c, 11.3, 5.1, "one crystal", colour="mutedtext")
    lines(c, 11.3, 0.95, ("in the blue: grains of", "sodium metal, 2.5 to 3 nm"), colour="ink", line=0.42)
    note(c, 0.4, 0.25, "a drawing after the words of papers, no photograph", "right")
