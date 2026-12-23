"""S14, Chapter 2, fig:giv-electron-moves-over. One electron goes from sodium to chlorine, and two ions are left."""

from _s14_02 import MARK, STRUT, atom, electron, on, page

from chb.figlib import FULL, figure

CL = [101, 79, 11, -11, -79, -101, 180]


@figure("s14-02-electron-moves-over", size=(FULL, 1.85), kind="particles",
        alt="Left: a sodium atom with 11 protons and the rings 2, 8, 1, and a chlorine atom with 17 protons and the rings 2, 8, 7. An arrow leads "
            "the outer electron of sodium to the free place in the outer ring of chlorine. Right: a sodium ion with the rings 2, 8, and a chloride ion with the rings 2, 8, 8.")
def electron_moves_over(c):
    page(c, FULL, 1.85)
    y = 2.75
    atom(c, 1.45, y, "11+", (2, 8, 1), last=[40])
    atom(c, 4.75, y, "17+", (2, 8, 7), last=CL)
    a, b = on(1.45, y, 1.18, 40), on(4.75, y, 1.18, 180)
    electron(c, *a, 0.08, ring="#B45309")
    c.circle(b, 0.11, color="#B45309", width=1.0, fill="white", dash="dashed")
    p = [(a[0] + 0.16, a[1] + 0.03), (a[0] + 0.75, a[1] + 0.1), (b[0] - 0.45, b[1] + 0.75), (b[0] - 0.09, b[1] + 0.15)]
    way = []
    for k in range(25):
        t = k / 24
        w = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
        way.append(tuple(sum(q * u[i] for q, u in zip(w, p, strict=True)) for i in (0, 1)))
    c.path(way, color="#B45309", width=1.6, arrow="->")
    c.arrow((6.25, y), (7.15, y), color="ink", width=2.0)
    atom(c, 8.45, y, "11+", (2, 8))
    atom(c, 11.8, y, "17+", (2, 8, 8), last=[101, 79, 11, -11, -79, -101, 169, 191])
    electron(c, *on(11.8, y, 1.18, 169), 0.08, ring="#B45309")
    for x, name, sum_ in ((1.45, r"\mathrm{Na}", "11 plus, 11 minus"), (4.75, r"\mathrm{Cl}", "17 plus, 17 minus"),
                          (8.45, r"\mathrm{Na^{+}}", "11 plus, 10 minus"), (11.8, r"\mathrm{Cl^{-}}", "17 plus, 18 minus")):
        c.label((x, 1.02), name, pos="center")
        c.text((x, 0.4), STRUT + sum_, color=MARK)
