"""P1, Chapter 5, fig:lin-uneven-stair. A stair with three uneven steps, taken in one jump and in two. The heights are the
energies of three packets of hydrogen, to scale."""

from _p1_05 import HC

from chb.figlib import WIDE, figure

E12, E23, E13 = HC / 121.57, HC / 656.46, HC / 102.57          # nm in empty space, the table of the section
assert [round(e, 3) for e in (E12, E23, E13)] == [10.199, 1.889, 12.088]
assert abs(E12 + E23 - E13) < 0.001


@figure("p1-05-uneven-stair", size=(WIDE, 2.5), kind="drawing",
        alt="The same stair twice, with three steps. From the third step to the second it is 1.889 electronvolts, and from "
            "the second to the first 10.199. On the left a ball falls in one jump, and the arrow says 12.088. On the "
            "right a ball falls in two jumps and stands on the second step between them. The arrows say 1.889 and 10.199.")
def uneven_stair(c):
    k = 0.215
    y1, y2, y3 = 0.0, k * E12, k * (E12 + E23)
    for x0, two, title in ((0.4, False, "one jump, one packet"), (7.3, True, "two jumps, two packets")):
        a, b, d = x0 + 1.5, x0 + 3.0, x0 + 5.3
        c.polygon([(x0, y1 - 0.25), (x0, y3), (a, y3), (a, y2), (b, y2), (b, y1), (d, y1), (d, y1 - 0.25)],
                  fill="#E5E7EB", color="ink", width=1.0)
        for x, y, n in ((x0 + 0.3, y3, "3"), (a + 0.3, y2, "2"), (d - 0.3, y1, "1")):
            c.text((x, y), n, pos="below", gap=3, size="footnotesize") if n != "1" else \
                c.text((x, y), n, pos="above", gap=3, size="footnotesize")
        r = 0.11
        balls = [(x0 + 1.0, y3)] + ([(a + 0.9, y2)] if two else []) + [(b + (0.6 if two else 1.0), y1)]
        for i, (x, y) in enumerate(balls):
            c.circle((x, y + r), r, fill="accent" if i == len(balls) - 1 else "white", color="accent", width=1.2)
        x = b + (0.6 if two else 1.0)
        c.segment((x0 + 1.0 + r, y3 + r), (x if not two else a + 0.9, y3 + r), color="accent", width=0.9, dash="dashed")
        if two:
            c.arrow((a + 0.9, y3 + r), (a + 0.9, y2 + 2 * r + 0.02), color="accent", width=1.4)
            c.text((a + 0.9, y3 + r), f"{E23:.3f} eV", pos="right", gap=6, size="footnotesize", color="accent")
            c.segment((a + 0.9 + r, y2 + r), (x, y2 + r), color="accent", width=0.9, dash="dashed")
            c.arrow((x, y2 + r), (x, y1 + 2 * r + 0.02), color="accent", width=1.4)
            c.text((x, (y1 + y2) / 2 + r), f"{E12:.3f} eV", pos="right", gap=6, size="footnotesize", color="accent")
        else:
            c.arrow((x, y3 + r), (x, y1 + 2 * r + 0.02), color="accent", width=1.4)
            c.text((x, (y1 + y3) / 2 + r), f"{E13:.3f} eV", pos="right", gap=6, size="footnotesize", color="accent")
        c.text((x0 + 2.65, y3 + 0.45), title, pos="above", gap=0, size="footnotesize")
