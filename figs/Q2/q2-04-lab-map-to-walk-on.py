"""Q2, Chapter 4, fig:min-lab-sheet. The sheet of the paper lab: 400 fields with a height and an arrow to the neighbour in the steepest direction down."""
from _q2_04 import FULL, FORCE, STRUT, figure, math, np, page, rows


@figure("q2-04-lab-map-to-walk-on", size=(FULL, 3.6), kind="graph",
        alt="A sheet of 20 by 20 fields, with the letters A to T along the top and the numbers 1 to 20 at the side. Each field has a height, from minus 146 to 792, and a small brown arrow to the neighbour that lies downhill.")
def chart(c):
    page(c, FULL, 3.6)
    w, h, x0, y1 = 0.63, 0.428, 0.62, 8.72
    data = {r["field"]: r for r in rows("Q2", "muller-brown", "extract", "lab-fields.csv")}
    assert len(data) == 400 and round(float(data["P8"]["height"])) == -146
    for k in range(21):
        c.segment((x0, y1 - k * h), (x0 + 20 * w, y1 - k * h), color="light", width=0.6)
        c.segment((x0 + k * w, y1), (x0 + k * w, y1 - 20 * h), color="light", width=0.6)
    for i in range(20):
        c.text((x0 + (i + 0.5) * w, y1 + 0.2), chr(65 + i), size="footnotesize")
        c.text((x0 - 0.12, y1 - (i + 0.5) * h), str(i + 1), pos="left", gap=0, size="footnotesize")
        for j in range(20):
            r = data[chr(65 + i) + str(j + 1)]
            right, down = float(r["slope_to_the_right"]), float(r["slope_downwards"])
            near = [(p, q) for p in (-1, 0, 1) for q in (-1, 0, 1) if (p, q) != (0, 0) and 0 <= i + p < 20 and 0 <= j + q < 20]
            p, q = min(near, key=lambda s: (s[0] * right + s[1] * down) / math.hypot(*s))
            at = np.array([x0 + (i + 0.83) * w, y1 - (j + 0.5) * h])
            u = np.array([p * w, -q * h]) / math.hypot(p * w, q * h)
            n = np.array([-u[1], u[0]])
            c.polygon([tuple(at + 0.1 * u), tuple(at - 0.07 * u + 0.055 * n), tuple(at - 0.07 * u - 0.055 * n)], color=None, fill=FORCE)
            c.text((x0 + (i + 0.70) * w, at[1]), "$" + str(int(r["height"])).replace("-", "{-}") + "$", pos="left", gap=0, size="tiny")
