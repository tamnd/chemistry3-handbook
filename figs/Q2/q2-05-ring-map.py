"""Q2, Chapter 5, fig:sad-ring-map. All shapes of the ring on a ball, by the numbers of Cremer and Pople, and the computed way over it."""
from _q2_05 import BACK, FULL, PASS, RING, STRUT, atoms, figure, lines, math, np, page, pucker, way_down

R, AT, LOOK, TILT = 2.75, np.array([4.6, 3.75]), 100.0, 14.0


def spot(theta, phi):
    """The place on the page of a point of the ball, and how near it is to the eye."""
    t, p, b = math.radians(theta), math.radians(phi - LOOK), math.radians(TILT)
    x, y, z = math.sin(t) * math.sin(p), math.sin(t) * math.cos(p), math.cos(t)
    return AT + R * np.array([x, z * math.cos(b) - y * math.sin(b)]), y * math.cos(b) + z * math.sin(b)


def trace(c, points, color, width, dash="solid"):
    """A line on the ball: the part behind it is thin and pale."""
    q = [spot(*p) for p in points]
    for a, b in zip(q, q[1:], strict=False):
        near = a[1] + b[1] > -0.02
        c.segment(a[0], b[0], color=color if near else "light", width=width if near else 0.7, dash=dash)


@figure("q2-05-ring-map", size=(FULL, 3.05), aspect="auto", kind="map",
        alt="A ball like a globe. A chair sits at the north pole and another one at the south pole. On the equator boats and twists take turns. A violet line runs from the north pole over a half-chair down to a twist on the equator, and a dashed one goes on over a second half-chair to the south pole.")
def chart(c):
    page(c, FULL, 3.05)
    c.circle(AT, R, color="muted", fill="#F1F5F9", width=0.9, layer=BACK)
    for t in (30, 60, 120, 150):
        trace(c, [(t, p) for p in range(0, 361, 6)], "light", 0.6)
    for p in range(0, 180, 30):
        trace(c, [(t, p) for t in range(0, 181, 6)] + [(t, p + 180) for t in range(180, -1, -6)], "light", 0.6)
    trace(c, [(90, p) for p in range(0, 361, 4)], "muted", 1.2)
    # the stored shapes stand where the rule says
    a = {n: pucker(atoms("ring-flip", n)[1]) for n in RING}
    assert min(a["chair"][1], 180 - a["chair"][1]) < 2 and abs(a["twist"][1] - 90) < 2 and abs(a["boat"][1] - 90) < 2
    assert abs((a["boat"][2] + 30) % 60 - 30) < 3 and abs(a["twist"][2] % 60 - 30) < 3 and abs(a["half-chair"][2] % 60 - 30) < 4
    # the way as computed. If it starts at the south pole, the atoms are counted from the next one, and north and south change places
    way = [pucker(q)[1:] for _, _, q in way_down()]
    if way[0][0] > 90:
        way = [(180 - t, p - 120) for t, p in way]
    end = way[-1][1]
    shift = 60 * round((LOOK - 10 - end) / 60)
    way = [(t, p + shift) for t, p in way]
    mean = way[-1][1]
    assert abs((mean % 60) - 30) < 4
    trace(c, [(0, mean)] + way, PASS, 2.4)
    trace(c, [(180 - t, p) for t, p in reversed(way)] + [(180, mean)], PASS, 1.6, dash="dashed")
    for k in range(12):
        q, near = spot(90, 30 * k)
        n = "twist" if k % 2 else "boat"
        c.circle(q, 0.13 if near > 0 else 0.09, color=RING[n], fill=RING[n] if near > 0 else "white", width=1.0)
    gate = a["half-chair"][1] if a["half-chair"][1] < 90 else 180 - a["half-chair"][1]
    for t in (gate, 180 - gate):
        for k in range(6):
            q, near = spot(t, 30 + 60 * k)
            if near > 0:
                c.circle(q, 0.12, color=PASS, fill="white", width=1.4)
    for t in (0, 180):
        q, near = spot(t, 0)
        c.circle(q, 0.17, color=RING["chair"], fill=RING["chair"] if near > 0 else "white", width=1.2)
    c.text(AT + (0, R + 0.42), STRUT + "chair", color=RING["chair"], gap=0)
    c.text(AT - (0, R + 0.38), STRUT + "the other chair", color=RING["chair"], gap=0)
    x = 8.5
    for y, color, full, words in ((6.2, RING["chair"], True, ("chair: 2, valleys",)),
                                  (5.35, PASS, False, ("half-chair: 6 in the north,", "6 in the south, passes")),
                                  (4.1, RING["twist"], True, ("twist: 6, valleys",)),
                                  (3.25, RING["boat"], True, ("boat: 6, passes",))):
        c.circle((x, y), 0.14, color=color, fill=color if full else "white", width=1.4)
        lines(c, x + 0.35, y, *words, pos="right", color=color)
    c.segment((x - 0.25, 2.3), (x + 0.2, 2.3), color=PASS, width=2.4)
    lines(c, x + 0.35, 2.3, "computed way", pos="right", color=PASS)
    c.segment((x - 0.25, 1.65), (x + 0.2, 1.65), color=PASS, width=1.6, dash="dashed")
    lines(c, x + 0.35, 1.65, "the same way, mirrored", pos="right", color=PASS)
