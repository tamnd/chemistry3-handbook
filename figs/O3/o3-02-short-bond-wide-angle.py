"""O3, Chapter 2: short bond wide angle."""

from _o3_02_draw import FULL, page, IN, math, np, SMALL_RING, words, figure


@figure("o3-02-short-bond-wide-angle", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Three measured shapes in front view. Propane: C-C 153 picometres and H-C-H 106 degrees. Cyclopropane: C-C 150 "
            "picometres and H-C-H 114.5 degrees. Ethene: C-C 134 picometres and H-C-H 117.6 degrees.")
def short_bond_wide_angle(c):
    page(c, FULL, 2.35)
    rows = [("propane", "153 pm", 1.53, 106.0, "106°"), ("cyclopropane", "150 pm", 1.501, 114.5, "114.5°"), ("ethene", "134 pm", 1.339, 117.6, "117.6°")]
    SC = 1.15
    for k, (name, length, d, angle, t) in enumerate(rows):
        x, y = 2.1 + 4.6 * k, 2.6
        p, q = np.array([x - 0.55, y]), np.array([x - 0.55 + SC * d, y])
        if name == "ethene":
            for s in (-0.07, 0.07):
                c.segment(p + (0, s), q + (0, s), color="ink", width=1.6)
        elif name == "propane":
            c.segment(p, q, color="ink", width=1.8)
            w = math.radians(180 - 112)
            c.segment(q, q + SC * 0.62 * np.array([math.cos(w), math.sin(w)]), color="ink", width=1.8)
        else:
            top = (p + q) / 2 + (0, SC * d * math.sqrt(3) / 2)
            for a, b in ((p, q), (p, top), (q, top)):
                c.segment(a, b, color="ink", width=1.8)
            c.circle(top, 0.1, fill="ink", color="ink", width=0.5)
        axis = 180 if name != "cyclopropane" else 210
        for s in (-1, 1):
            a = math.radians(axis + s * angle / 2)
            e = np.array([math.cos(a), math.sin(a)])
            c.segment(p, p + SC * 0.86 * e, color=SMALL_RING, width=1.6)
            words(c, *(p + SC * 1.08 * e), "H", SMALL_RING)
        c.arc(p, 0.45, axis - angle / 2, axis + angle / 2, color=IN, width=1.0)
        e = np.array([math.cos(math.radians(axis)), math.sin(math.radians(axis))])
        words(c, *(p + 0.62 * e), t, IN, pos="left")
        for o in (p, q):
            c.circle(o, 0.1, fill="ink", color="ink", width=0.5)
        words(c, (p[0] + q[0]) / 2 + 0.05, y - 0.35, length, pos="center")
        words(c, x, 0.55, name)
    words(c, 6.7, 5.55, "each H$-$C$-$H angle turned flat into the page", "mutedtext")
