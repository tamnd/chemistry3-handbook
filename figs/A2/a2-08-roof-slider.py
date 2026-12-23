"""A2, Chapter 8, fig:cpl-roof-slider. The still picture of the moving figure: two partners at four distances."""

from _a2_08 import FULL, GREY, STRUT, drawn, figure, page, solved

HZ, ONE = 0.042, 0.75                              # centimetres for one hertz, and for a line with the height 1


@figure("a2-08-roof-slider", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Four rows with the same scale. At 200 Hz there are two clean doublets. At 40 Hz their inner lines are higher. At 20 Hz four lines stand close together, low, high, high, low. "
            "At 0 Hz there is one tall line in the middle.")
def roof(c):
    page(c, FULL, 3.4)
    for gap, y0 in ((200, 7.1), (40, 5.85), (20, 4.4), (0, 1.0)):
        c.segment((2.1, y0), (12.2, y0), color="ink", width=0.6)
        drawn(c, lambda f: 7.15 - f * HZ, y0, 4 * ONE, solved((gap / 2, -gap / 2), {(0, 1): 8}), -119, 119, 1.0, 4.0, line=1.2)
        c.text((0.1, y0 + 0.3), STRUT + f"{gap} Hz", pos="right", gap=0)
    for t in (100, 50, 0, -50, -100):
        c.tick((7.15 - t * HZ, 1.0), (0, 1), length=5)
        c.label((7.15 - t * HZ, 1.0), str(t).replace("-", "\u2212"), pos="below", size="footnotesize", gap=3.4, tick=True)
    c.text((7.15, 0.08), STRUT + "distance from the middle in hertz")
    c.text((0.1, 8.35), STRUT + "distance", color=GREY, pos="right", gap=0)
