"""A2, Chapter 7, fig:shi-ring-field. Benzene from the edge, with the field lines of the ring current, computed for two circles of current."""

from _a2_07 import ALIEN, FIELD, FULL, STRUT, field_line, figure, loop_field, nucleus, page


@figure("a2-07-ring-with-field-lines", size=(FULL, 3.2), aspect="auto", kind="particles",
        alt="Benzene from the edge is a short thick line with a proton at each end. Closed field lines go down through the middle of the "
            "ring and come up again outside, at the protons. Long arrows at both sides go up, the field of the magnet.")
def ring_field(c):
    page(c, FULL, 3.2)
    ox, oy, k = 6.73, 4.05, 1.12
    assert loop_field(1e-6, 0)[1] < 0 < loop_field(2.481, 0)[1]
    for start in (0.72, 0.9, 1.06, 1.24):
        line = field_line(start)
        for side in (1, -1):
            pts = [(ox + side * k * r, oy + k * y) for r, y in line]
            keep = [p for p in pts if abs(p[0] - ox) < 5.4 and 0.3 < p[1] < 7.8]
            first = next((i for i, p in enumerate(pts) if p not in keep), None)
            parts = [pts] if first is None else [pts[:first], [p for p in pts[first:] if p in keep]]
            for part in parts:
                c.path(part, color=ALIEN, width=1.1)
            j = 3
            c.arrow(pts[j], pts[j + 6], color=ALIEN, width=1.1)            # down in the middle
            m = len(pts) // 2
            if pts[m] in keep:
                c.arrow(pts[m - 3], pts[m + 3], color=ALIEN, width=1.1)    # up on the outside
    c.segment((ox - 1.397 * k, oy), (ox + 1.397 * k, oy), color="ink", width=4.5)
    for side in (1, -1):
        c.segment((ox + side * 1.397 * k, oy), (ox + side * 2.481 * k, oy), color="ink", width=1.6)
        nucleus(c, ox + side * 2.481 * k, oy, 0.17)
    for x in (0.55, 12.91):
        c.arrow((x, 0.9), (x, 7.3), color=FIELD, width=2.2)
    c.text((0.1, 7.75), STRUT + "field of the magnet", color=FIELD, pos="right", gap=0)
    c.text((ox, 7.75), STRUT + "against the magnet", color=ALIEN)
    c.text((13.36, 0.35), STRUT + "with the magnet at the H", pos="left", gap=0, color=ALIEN)
