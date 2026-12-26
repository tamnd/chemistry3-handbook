"""O3, Chapter 2: check picture and fact."""

from _o3_02_draw import FULL, page, CENTRE, frame, LARGE_RING, lines, np, ring, SMALL_RING, words, figure


@figure("o3-02-check-picture-and-fact", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four facts on the left: density lies outside the line between two atoms; the angle H-C-H is 114.5 degrees; the "
            "strain is 115 kilojoules per mole; the ring takes up a hydrogen ion nearly like propene. Two pictures on the "
            "right: three bent bonds, and Walsh's orbitals. Rings mark the ends of the arrows.")
def check_picture_and_fact(c):
    page(c, FULL, 2.75)
    for k, (a, t) in enumerate((("1", ["Density lies outside the line", "between two atoms."]), ("2", ["The angle H$-$C$-$H is 114.5°."]),
                                ("3", ["The strain is 115 kJ/mol."]), ("4", ["The ring takes up a hydrogen ion", "nearly like propene."]))):
        y = 6.1 - 1.6 * k
        frame(c, 0.2, y - 0.62, 7.0, y + 0.62)
        words(c, 0.55, y, r"\textbf{" + a + "}", LARGE_RING)
        lines(c, 1.0, y, t, pos="right")
        c.circle((7.35, y), 0.09, fill="white", color="ink", width=0.8)
    for y, t, kind in ((5.1, ["bent", "bonds"], 0), (1.95, ["Walsh's", "orbitals"], 1)):
        c.circle((9.0, y), 0.09, fill="white", color="ink", width=0.8)
        frame(c, 9.4, y - 1.2, 13.2, y + 1.2, SMALL_RING)
        p = [np.array(v) for v in ring(3, 10.55, y - 0.18, 1.25)]
        mid = np.array([10.55, y - 0.18])
        for k in range(3):
            a, b = p[k], p[(k + 1) % 3]
            if kind:
                c.segment(p[k], p[k] + 0.5 * (mid - p[k]), color=CENTRE, width=3.0)
                u = (mid - p[k]) / np.linalg.norm(mid - p[k])
                v = np.array([-u[1], u[0]])
                c.segment(p[k] - 0.4 * v, p[k] + 0.4 * v, color="#BE123C", width=3.0)
            else:
                m = (a + b) / 2
                u = (m - mid) / np.linalg.norm(m - mid)
                t0 = np.linspace(0, 1, 20)[:, None]
                c.path((1 - t0) ** 2 * a + 2 * t0 * (1 - t0) * (m + 0.55 * u) + t0 ** 2 * b, color=CENTRE, width=3.0)
            c.circle(p[k], 0.09, fill="ink", color="ink", width=0.5)
        lines(c, 11.55, y, t, pos="right")
