"""Q2, Chapter 5, fig:sad-boat. The boat between two twists that are mirror images."""
from _q2_05 import FULL, RING, STRUT, atoms, figure, frame, math, nearest, np, num, page, ring, ring_draw, ring_heights, ring_place, waves_of


@figure("q2-05-boat-is-a-pass", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Three rings of six carbon atoms over a curve with a low hill. In the middle the boat stands on top of the hill. On the left and on the right a twist lies in a hollow, and the two twists are mirror images of each other.")
def chart(c):
    page(c, FULL, 2.6)
    boat, twist = atoms("ring-flip", "boat")[1], atoms("ring-flip", "twist")[1]
    one, two = nearest(twist, boat), nearest(twist, boat, mirror=True)
    assert max(one[1], two[1]) < 45 and abs(one[1] - two[1]) < 2
    e, w = ring_heights(), waves_of(ring, "shape", "boat")
    assert e["boat"] > e["twist"] and w[0] < 0 < w[1]
    axes = ring_place(boat)[1]
    lo = 5 * math.floor(e["twist"] / 5 - 0.6)
    f = frame(c, (0, 13.4), (lo, lo + 15), (0, 0.1, 13.4, 3.5))
    x = np.linspace(1.2, 12.2, 221)
    mid, wide = (e["boat"] + e["twist"]) / 2, (e["boat"] - e["twist"]) / 2
    c.path([f(t, mid + wide * math.cos(2 * math.pi * (t - 6.7) / 8.6)) for t in x], color="muted", width=1.6)
    for t, name, q in ((2.4, "twist", one[0]), (6.7, "boat", boat), (11.0, "twist", two[0])):
        p = f(t, e[name])
        c.segment(p - (0.75, 0), p + (0.75, 0), color=RING[name], width=2.6)
        c.text(p - (0, 0.4), STRUT + f"{name}, {num(e[name], 1)} kJ/mol", color=RING[name], gap=0)
        ring_draw(c, (t, 4.75), q, scale=0.0086, turn=TURN, tilt=20, axes=axes, color=RING[name], rh=0.085)
    c.text(f(6.7, e["boat"]) - (0, 0.85), STRUT + f"{-w[0]:.0f}i", color=RING["boat"], gap=0)


TURN = 25.0
