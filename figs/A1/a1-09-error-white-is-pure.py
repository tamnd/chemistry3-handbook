"""A1, Chapter 9, fig:grv-error-white. Two white powders that look alike; the lens shows a pure one and one with guests."""

from _a1_09 import AG, ANALYTE, CL, GUEST, STRUT, W, ball, heap, page, salt, watch_glass

from chb.figlib import FULL, figure

H = 2.75


def water(c, x, y, r=0.1):
    """One water molecule."""
    c.circle((x, y), r, n=18, fill="#B91C1C", color=None)
    for s in (-1, 1):
        c.circle((x + s * 0.95 * r, y + 0.7 * r), 0.6 * r, n=14, fill="white", color="#64748B", width=0.5)


@figure("a1-09-error-white-is-pure", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two watch glasses with the same white heap. A lens on the left powder shows chloride and silver ions that take turns. A lens on the right powder shows the same crystal with a hole, and in the hole are two nitrate ions, "
            "two silver ions and three water molecules.")
def powders(c):
    page(c, FULL, H)
    s, a = W / 2, 0.4
    for i in (0, 1):
        x0 = i * s
        x = x0 + 1.75
        watch_glass(c, x, 3.4, 2.6)
        heap(c, x, 3.42, 1.9, 0.85)
        c.text((x, 5.2), STRUT + "\\textbf{white}")
        cx, cy = x0 + 4.75, 3.95
        c.segment((x + 0.5, 3.95), (cx - 1.66, cy), color="muted", width=0.9)
        nx, ny = 6, 6
        ox, oy = cx - 2.5 * a, cy - 2.5 * a
        c.circle((cx, cy), 1.66, n=72, fill="white", color="#4B5563", width=1.6)
        hole = [(p, q) for p in range(1, 5) for q in range(1, 5) if (p, q) not in ((1, 1), (4, 4), (1, 4), (4, 1))] if i else []
        got = salt(c, ox, oy, nx, ny, a, holes=hole)
        assert got["Cl"] == got["Ag"]
        if i:
            for u, v in ((-0.55, 0.12), (0.32, -0.52)):
                ball(c, cx + u, cy + v, "guest", a)
            for u, v in ((-0.12, 0.12 + 0.4), (0.55, 0.18)):
                ball(c, cx + u, cy + v, "Ag", a)
            for u, v in ((-0.12, 0.02), (-0.3, -0.45), (0.22, 0.42)):
                water(c, cx + u, cy + v)
    y = 1.45
    c.text((0.5 * s, y), STRUT + "pure")
    c.text((1.5 * s, y), STRUT + "with silver nitrate and water")
    for x, kind, t, colour in ((1.0, "Ag", "silver", AG), (3.6, "Cl", "chloride", CL), (6.6, "guest", "nitrate", GUEST)):
        ball(c, x, 0.5, kind, a)
        c.text((x + 0.35, 0.5), STRUT + t, pos="right", color=colour)
    water(c, 9.5, 0.47, 0.12)
    c.text((9.85, 0.5), STRUT + "water", pos="right", color=ANALYTE)
