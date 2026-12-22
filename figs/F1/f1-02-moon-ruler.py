"""F1, Chapter 2, fig:lgs-moon-ruler. One ruler for hydrogen ions, 1 mm for 1e-14 mol/L, in three windows up to 10 million km."""

from _f1_02 import BLUE, MOON, PLACE, RED

from chb.figlib import FULL, figure, tint

LONG = 18.6                                            # units, the length of each window


@figure("f1-02-moon-ruler", size=(FULL, 2.6), kind="drawing",
        alt="Three windows of one ruler. The first is 10 centimetres long and has pH 14 at 1 millimetre, pH 13 at 1 centimetre and "
            "pH 12 at 10 centimetres. The second is 1,000 kilometres long and has pH 7 near its beginning, pH 6 at "
            "100 kilometres and pH 5 at its end. The third is 10 million kilometres long. The Moon and pH 2 are near its "
            "beginning, and pH 1 is at its end.")
def moon_ruler(c):
    rows = ((7.4, 100.0, "10 cm", (14, 13, 12)), (3.7, 1e9, "1{,}000 km", (7, 6, 5)), (0.0, 1e13, "10 million km", (2, 1)))
    for y, end, name, marks in rows:
        c.polygon([(0, y), (LONG, y), (LONG, y + 0.55), (0, y + 0.55)], fill=tint(BLUE, 0.75), color=BLUE, width=0.8)
        for i in range(11):
            c.segment((LONG * i / 10, y + 0.55), (LONG * i / 10, y + (0.12 if i in (0, 10) else 0.33)), color=BLUE, width=0.6)
        c.text((0, y), "0", pos="below", size="footnotesize", gap=3)
        c.text((LONG, y), name, pos="below left" if name != "10 cm" else "below", size="footnotesize", gap=3)
        for ph in marks:
            x = LONG * PLACE[ph] / end
            assert 0 < x <= LONG
            c.segment((x, y), (x, y + 1.1), color=RED, width=1.3)
            left = x < 0.5
            c.text((x, y + 1.1), f"pH {ph}", pos="above left" if left else "above", gap=1, color=RED)
    x = LONG * MOON * 1e6 / 1e13
    c.segment((x, 0.55), (x, -0.95), color="ink", width=0.8)
    c.circle((x, -1.2), 0.25, fill=tint("muted", 0.6), color="ink", width=0.8)
    c.text((x + 0.25, -1.2), "the Moon", pos="right", gap=3)
    for y in (6.35, 2.65):
        c.text((LONG / 2, y), "10 million times as long", pos="center", color="muted") if y > 5 else c.text(
            (LONG / 2, y), "10,000 times as long", pos="center", color="muted")
    assert 1e9 / 100 == 1e7 and 1e13 / 1e9 == 1e4
