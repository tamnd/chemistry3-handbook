"""A2, Chapter 7, fig:shi-mixture. Two substances in one tube: areas of 30 and 45, and the areas for one proton. Invented."""

from _a2_07 import ALIEN, FULL, PROTON, STRUT, WIDE, Sheet, figure, np, page, tint


@figure("a2-07-mixture", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Above, a sheet with two signals: at 2.1 ppm the first substance with an area of 30, made by 3 protons, and at 1.2 ppm the "
            "second with an area of 45, made by 9 protons. Below, two bars of blocks: 30 divided by 3 is 10, and 45 divided by 9 is 5.")
def mixture(c):
    page(c, FULL, 3.0)
    s = Sheet(c, (0.4, WIDE - 0.4, 3.9, 7.4), 3, 0, "proton", (3, 2, 1, 0), "shift of the proton in ppm")
    two = ((2.1, 30, 3, "first substance", PROTON), (1.2, 45, 9, "second substance", ALIEN))
    for v, area, n, words, ink in two:
        x = np.linspace(-0.3, 0.3, 161)
        top = 0.68 * area / 45
        c.path([(s.x(v + u), s.y(top * 0.0004 / (u * u + 0.0004))) for u in x], color=ink, width=1.5)
        s.name(v, top + 0.03, f"area {area}", colour=ink)
        c.text((s.x(v) - 0.35, s.y(0.2)), STRUT + ("CH$_{3}$" if n == 3 else "3 CH$_{3}$"), color=ink, pos="left", gap=0)
    for k, (_, area, n, words, ink) in enumerate(two):
        y = 1.85 - 1.15 * k
        c.text((0.4, y), STRUT + words, color=ink, pos="right", gap=0)
        c.text((4.0, y), STRUT + f"{area} / {n} = {area // n}", pos="right", gap=0)
        for j in range(area // n):
            c.rounded_rect(6.6 + 0.6 * j, y - 0.24, 7.08 + 0.6 * j, y + 0.24, 0.08, color=ink, width=0.9, fill=tint(ink, 0.6))
    assert 30 / 3 == 2 * 45 / 9
