"""A tray with one layer of beads, laid by a program: three grains, their borders and a few empty places. Three fields are marked for counting."""

from _m2_vac import *

D, W, H = 0.6, 12.0, 7.0                               # the bead and the tray in cm, true size on paper
FIELDS = (("A", 2.1, 4.15), ("B", 5.5, 3.3), ("C", 9.0, 1.85))
RADIUS = 1.1
GONE = ((2.1, 4.5), (2.7, 1.6), (6.6, 1.6), (10.9, 2.6))


def grain(ox, oy, turn, inside):
    a, out, s = math.radians(turn), [], 1.012 * D
    for i in range(-30, 31):
        for j in range(-30, 31):
            u, v = s * (i + j / 2), s * j * math.sqrt(3) / 2
            x, y = ox + u * math.cos(a) - v * math.sin(a), oy + u * math.sin(a) + v * math.cos(a)
            if D / 2 <= x <= W - D / 2 and D / 2 <= y <= H - D / 2 and inside(x, y):
                out.append((x, y))
    return out


def beads():
    """The middles of all beads. A bead that would overlap with an earlier one is left out."""
    def left(x, y):
        return x < 4.6 + 0.35 * (y - 3.5)

    def top(x, y):
        return not left(x, y) and y > 3.6 + 0.25 * (x - 8)
    out = []
    for ox, oy, turn, inside in ((0.3, 0.3, 0, left), (11.7, 6.7, 19, top), (8.0, 0.3, 8, lambda x, y: not left(x, y) and not top(x, y))):
        out += [q for q in grain(ox, oy, turn, inside) if all(math.dist(q, p) >= 0.995 * D for p in out)]
    for g in GONE:
        out.remove(min(out, key=lambda p: math.dist(p, g)))
    return out


def touching(p, all_beads):
    """How many beads touch the bead p, or nearly do."""
    return sum(0 < math.dist(p, q) < 1.12 * D for q in all_beads)


def field(k, all_beads):
    """The beads of a field: those with their middle in the circle."""
    _, x, y = FIELDS[k]
    return [p for p in all_beads if math.dist(p, (x, y)) < RADIUS]


@figure("m2-09-lab-tray-with-gaps", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="A tray from above, 12 centimetres wide, with about 220 beads of 6 millimetres in one layer. In three areas the beads lie in straight rows, and the rows of each area have another direction. Between the areas there are crooked borders with small gaps. At four places inside the areas a bead is missing. Three dashed circles are marked A, B and C. A bar has the length of 20 millimetres.")
def tray(c):
    page(c, FULL, 3.55)
    ox, oy = 0.8, 1.25
    c.polygon([(ox - 0.12, oy - 0.12), (ox + W + 0.12, oy - 0.12), (ox + W + 0.12, oy + H + 0.12), (ox - 0.12, oy + H + 0.12)], fill="#FBF7EF", color=EDGE, width=2.0)
    for x, y in beads():
        c.circle((ox + x, oy + y), D / 2, fill=tint(TEAL, 0.78), color=TEAL, width=0.7)
    for t, x, y in FIELDS:
        c.circle((ox + x, oy + y), RADIUS, color=ROSE, width=1.6, dash="dashed")
        c.circle((ox + x - 0.78, oy + y + 0.78), 0.22, fill="white", color=ROSE, width=1.2)
        words(c, ox + x - 0.78, oy + y + 0.78, t, colour=ROSE)
    c.segment((ox, 0.62), (ox + 2, 0.62), color="ink", width=2.2)
    words(c, ox + 2.15, 0.62, "20 mm", "right")
    note(c, 12.9, 0.62, "laid by a program, no photograph")
