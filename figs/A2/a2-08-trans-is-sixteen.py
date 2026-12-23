"""A2, Chapter 8, fig:cpl-trans-sixteen. The double bond of 4-coumaric acid, measured, and of its cis twin, computed."""

from _a2_08 import AXIS, BIG, FULL, GREY, SMALL, STRUT, draw, drawn, figure, measured, molecules, page, sheet, solved, span

WIDTH = 34                                         # centimetres for one ppm


@figure("a2-08-trans-is-sixteen", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Two rows with the same scale. Above the trans form of 4-coumaric acid with two measured doublets whose lines are 16.0 Hz apart; two tall lines of the ring lie "
            "over the first one. Below the cis form with two computed doublets whose lines are 12.8 Hz apart.")
def twins(c):
    page(c, FULL, 3.5)
    for y0, path, parts, step, ink in (
            (5.25, "structures/4-coumaric-acid.yaml", ((7.55, 7.45, (7.54, 7.50, 7.46), (7.513, 7.481)), (6.34, 6.24, (6.32, 6.28), (6.306, 6.274))), 16.0, BIG),
            (1.05, "structures/4-coumaric-acid-cis.yaml", ((6.33, 6.23, (6.32, 6.28, 6.24), None), (5.81, 5.71, (5.80, 5.76, 5.72), None)), 12.8, SMALL)):
        draw(c, molecules.structure(path), 2.15, y0 + 1.75, 0.55)
        c.text((2.15, y0 - 0.5), STRUT + ("trans, measured" if step == 16.0 else "cis, computed"), color=GREY)
        for k, (left, right, ticks, pair) in enumerate(parts):
            x0 = 5.2 + 4.35 * k
            s = sheet(c, (x0, x0 + WIDTH * (left - right), y0, y0 + 2.6), left, right, ticks, axis="")
            if pair:
                measured(c, s, 591)
            else:
                lines = solved((6.28 * 500, 5.76 * 500), {(0, 1): step})
                drawn(c, lambda f, s=s: s.x(f / 500), y0, 2.3, lines, right * 500, left * 500, 1.6, 1.05)
                near = [f / 500 for f, _ in lines if right < f / 500 < left]
                pair = (max(near), min(near))
            top = y0 + (2.75 if k == 0 or step == 12.8 else 2.55)
            for v in pair:
                c.segment((s.x(v), top - 0.25), (s.x(v), top + 0.12), color=ink, width=0.9)
            span(c, s.x(pair[0]), s.x(pair[1]), top, f"{step:.1f} Hz", ink, gap=2)
    c.text((9.1, 0.25), STRUT + AXIS)
