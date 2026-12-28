"""Q2, Chapter 5, fig:sad-ring-lists. The first waves of the four shapes of the ring."""
from _q2_05 import BACK, BAD, FULL, MEASURED, RING, STRUT, atoms, figure, frame, num, page, ring, ring_draw, tint, waves_of


@figure("q2-05-number-of-imaginary-waves", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Four horizontal lines, one for each shape: chair, half-chair, twist and boat. Short marks stand on them for the lowest wavenumbers. Left of zero the ground is shaded. The half-chair and the boat have one mark there, and the chair and the twist have none.")
def chart(c):
    page(c, FULL, 2.9)
    w = {n: waves_of(ring, "shape", n) for n in RING}
    assert [sum(v < 0 for v in w[n]) for n in ("chair", "half-chair", "twist", "boat")] == [0, 1, 0, 1]
    lo = -50 * int(-min(min(v) for v in w.values()) / 50 + 1.4)
    f = frame(c, (lo, 520), (0, 1), (4.3, 0, 13.1, 1))
    y0 = 1.15
    c.polygon([(f(lo, 0)[0], y0), (f(0, 0)[0], y0), (f(0, 0)[0], 7.1), (f(lo, 0)[0], 7.1)], color="white", fill=tint(BAD, 0.92), width=0, layer=BACK)
    c.segment((f(0, 0)[0], y0), (f(0, 0)[0], 7.1), color="muted", width=0.8)
    for i, n in enumerate(("chair", "half-chair", "twist", "boat")):
        y = 6.15 - 1.42 * i
        ring_draw(c, (3.15, y + 0.1), atoms("ring-flip", n)[1], scale=0.0056, turn=20, tilt=20, h=False, color=RING[n])
        c.text((0.25, y + 0.05), STRUT + n, pos="right", gap=0, color=RING[n])
        c.segment(f(lo, 0) * (1, 0) + (0, y), f(520, 0) * (1, 0) + (0, y), color="light", width=0.8)
        for v in w[n]:
            if v < 520:
                x = f(v, 0)[0]
                c.segment((x, y - 0.02), (x, y + 0.5), color=BAD if v < 0 else MEASURED, width=2.0)
                if v < 0:
                    c.text((x, y - 0.25), STRUT + f"{-v:.0f}i", color=BAD, gap=0, size="footnotesize")
    c.segment((f(lo, 0)[0], y0), (f(520, 0)[0], y0), color="ink", width=0.8)
    for t in range(-300, 501, 100):
        if t > lo:
            c.segment((f(t, 0)[0], y0), (f(t, 0)[0], y0 - 0.1), color="ink", width=0.8)
            c.text((f(t, 0)[0], y0 - 0.32), f"{-t}i" if t < 0 else num(t, 0), size="footnotesize")
    c.text((8.7, 0.35), STRUT + "wavenumber, cm⁻¹")
