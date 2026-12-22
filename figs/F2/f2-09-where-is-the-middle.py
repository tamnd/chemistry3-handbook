"""F2, Chapter 9, fig:tlc-where-is-the-middle. A spot with a tail, and three people who measure it."""

from _f2_09 import BLUE, FRONT, page, ruler, strip, tail

from chb.figlib import WIDE, figure

WHERE = (("Ann", 36, 0.69), ("Cem", 34, 0.65), ("Ben", 32, 0.62))
assert all(round(y / FRONT, 2) == v for _, y, v in WHERE)
assert (40 + 24) / 2 == 32          # the middle between the ends of the colour, which is the place of Ben


@figure("f2-09-where-is-the-middle", size=(WIDE, 2.7), kind="apparatus",
        alt="Part of a strip beside a ruler. A blue spot is darkest at 36 millimetres and has a pale tail down to 24 millimetres. Three lines show where Ann, Cem and Ben put its middle: at 36, 34 and 32 millimetres, "
            "which give 0.69, 0.65 and 0.62.")
def where_is_the_middle(c):
    page(c, WIDE, 2.7)
    k = 0.19
    x0, base = 2.6, 0.3
    p0 = lambda x, y: (x0 + k * x, base + k * (y - 18))
    c.path([p0(0, 19), p0(20, 19), p0(20, 48), p0(0, 48)], closed=True, fill="#E2E4DC", color="#8A7F6A", width=0.8)
    tail(c, p0(10, 36), BLUE, 4.0 * k, 4.0 * k, 9.5 * k)
    c.path([p0(20.2, 19), p0(24.6, 19), p0(24.6, 48), p0(20.2, 48)], closed=True, fill="#F4ECD2", color="#8A7F6A", width=0.7)
    for y in range(20, 48):
        c.segment(p0(20.2, y), p0(21.8 if y % 10 == 0 else 21.2 if y % 5 == 0 else 20.8, y), width=0.8 if y % 10 == 0 else 0.5)
        if y % 10 == 0:
            c.text(p0(24.3, y), str(y), pos="left", gap=0, size="scriptsize")
    for (name, y, v), dy in zip(WHERE, (0.35, 0, -0.35), strict=True):
        q = p0(25.2, y)
        c.segment(p0(5.0, y), q, color="ink", width=0.9)
        c.path([q, (q[0] + 0.35, q[1] + dy)], width=0.9)
        c.text((q[0] + 0.45, q[1] + dy), f"{name}: {y} mm, {v:.2f}", pos="right", gap=0, size="footnotesize")
