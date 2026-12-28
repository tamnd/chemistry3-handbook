"""Q2, Chapter 4, fig:min-map. The test surface of Müller and Brown as a map with three valleys and two passes."""
from _q2_04 import BAD, FULL, STRUT, figure, land, num, page, rows


@figure("q2-04-map-of-the-test-surface", size=(FULL, 3.6), kind="graph",
        alt="A map with lines of equal height. A long deep valley lies aslant at the upper left, with its lowest place at minus 146.7. At the lower right is a second valley, minus 108.2, and a shallow one, minus 80.8, lies between them. "
            "Two crosses mark the passes: a high one between the left and the middle valley, and a low one between the middle and the right valley.")
def chart(c):
    page(c, FULL, 3.6)
    f = land(c, (-1.7, 1.3), (-0.4, 2.1), (1.1, 0.75, 13.2, 8.95), xticks=(-1.5, -1, -0.5, 0, 0.5, 1), yticks=(0, 0.5, 1, 1.5, 2))
    where = {"left valley": (0, 0.42), "middle valley": (0, 0.42), "right valley": (0.0, -0.42), "high pass": (-1.0, -0.38), "low pass": (1.15, 0.32)}
    for r in rows("Q2", "muller-brown", "extract", "places.csv"):
        p, name = f(float(r["x"]), float(r["y"])), r["place"]
        if "valley" in name:
            c.point(p, color="ink", r=2.6)
        else:
            for s in (1, -1):
                c.segment(p - (0.12, 0.12 * s), p + (0.12, 0.12 * s), color=BAD, width=1.8)
        c.text(p + where[name], STRUT + f"{name} {num(float(r['height']), 1)}", color=BAD if "pass" in name else "ink", gap=0, halo=True)
