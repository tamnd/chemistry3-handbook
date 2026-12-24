"""I2, Chapter 3, fig:cis-three-counts. The number of forms that three shapes foretell for three formulas."""

from _i2_03 import forms, page, tint

from chb.figlib import FULL, figure

SHAPES = (("hexagon", "flat hexagon", "#64748B"), ("prism", "prism", "#B45309"), ("octahedron", "octahedron", "#0F766E"))
ROWS = (("MA4B2", r"$\mathrm{MA_4B_2}$"), ("MA3B2C", r"$\mathrm{MA_3B_2C}$"), ("MA2B2C2", r"$\mathrm{MA_2B_2C_2}$"))


@figure("i2-03-three-counts", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Bars for three formulas and three shapes. With four A and two B: hexagon 3, prism 3 or 4, octahedron 2. With three, two and one: hexagon 6, prism 6 "
            "or 10, octahedron 3. With two of each: hexagon 11, prism 11 or 18, octahedron 5 or 6. The second number counts mirror images as two.")
def three_counts(c):
    page(c, FULL, 2.95)
    x0, step = 4.75, 0.405
    for v in range(0, 19, 3):
        c.segment((x0 + step * v, 0.95), (x0 + step * v, 7.3), color="light", width=0.8)
        c.text((x0 + step * v, 0.68), rf"\strut {v}", gap=0, color="mutedtext", size="footnotesize")
    for g, (key, words) in enumerate(ROWS):
        top = 7.1 - 2.12 * g
        c.text((0.15, top - 0.82), r"\strut " + words, pos="right", gap=0)
        for k, (shape, name, hue) in enumerate(SHAPES):
            two, one = forms(key, shape)[1]
            y = top - 0.58 * k
            c.text((x0 - 0.15, y - 0.24), r"\strut " + name, pos="left", gap=0)
            c.polygon([(x0, y - 0.45), (x0 + step * one, y - 0.45), (x0 + step * one, y - 0.03), (x0, y - 0.03)], fill=tint(hue, 0.35), color=hue, width=1.0)
            if two > one:
                c.path([(x0 + step * one, y - 0.45), (x0 + step * two, y - 0.45), (x0 + step * two, y - 0.03), (x0 + step * one, y - 0.03)], color=hue,
                       width=1.2, dash="dashed")
            c.text((x0 + step * two + 0.12, y - 0.24), rf"\strut {one}" + (f" ({two})" if two > one else ""), pos="right", gap=0)
    c.text((x0 + step * 9, 0.2), r"\strut number of forms", gap=0, color="mutedtext")
