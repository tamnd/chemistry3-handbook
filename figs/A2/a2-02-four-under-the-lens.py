"""A2, Chapter 2, fig:mas-lens. Four gases of the whole mass 44 at three resolving powers."""

from _a2_02 import FULL, GASES, MASS, STRUT, Sheet, curve, exact, figure, page, tex

IONS = [(exact(f, True), 1.0) for _, f, _ in GASES]


@figure("a2-02-four-under-the-lens", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="Three curves over the same axis from 43.95 to 44.10. At a resolving power of 1000 there is one broad hump. At 3000 there "
            "are three hills, and the first one is broad because it holds carbon dioxide and dinitrogen monoxide. At 10000 there are "
            "four separate narrow hills over the four exact masses.")
def lens(c):
    page(c, FULL, 3.55)
    for k, r in enumerate((1000, 3000, 10000)):
        y = 6.3 - 2.55 * k
        s = Sheet(c, (3.0, 13.1, y, y + 1.95), 43.95, 44.10, "", (43.96, 43.98, 44.02, 44.04, 44.06, 44.08) if k == 2 else (),
                  "mass of the ion in u" if k == 2 else "", MASS, gap=0.82)
        if k == 2:
            c.tick((s.x(44), y), (0, 1), length=5)
            c.label((s.x(44), y), "44.00", pos="below", size="footnotesize", gap=3.4, tick=True)
        curve(c, s, IONS, r)
        c.text((0.2, y + 1.0), STRUT + f"$R$ = {r}" if r < 10000 else STRUT + "$R$ = 10{,}000", pos="right", gap=0)
        c.text((0.2, y + 0.5), STRUT + ("one hump", "three hills", "four hills")[k], pos="right", gap=0, color="mutedtext")
        for _, f, _ in GASES:
            x = s.x(exact(f, True))
            c.segment((x, y), (x, y - 0.12), color="ink", width=1.0)
            if k == 0:
                c.text((x + {"CO2": -0.25, "N2O": 0.25}.get(f, 0), 8.65), STRUT + tex(f))
