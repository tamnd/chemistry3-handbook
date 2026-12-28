"""M1, Chapter 13, fig:hrd-map-of-two-temperatures. Ten plastics on one scale of temperatures."""

from _m1_13 import COLD, HOT, ROOM, TEN, Scale, minus, page, words

from chb.figlib import FULL, figure


@figure("m1-13-map-of-two-temperatures", size=(FULL, 3.6), kind="phase-map",
        alt="Ten rows on a scale from minus 120 to 260 degrees Celsius. Polyethylene minus 100 and 132, natural rubber minus 72 and 6 to 16, polypropylene 0 and 160 to 166, nylon 6 47 and 215 to 218, PLA 60 "
            "to 65 and 150 to 160, PET 70 and 248 to 250, PVC 80, polystyrene 95, acrylic glass 105, polycarbonate 145. The last four have no melting mark. A dashed line stands at 20 degrees.")
def ten(c):
    page(c, FULL, 3.6)
    s = Scale(4.6, 13.2, -120, 260)
    s.axis(c, 1.3, [-100, -50, 0, 50, 100, 150, 200, 250], grid=8.1, name="temperature, °C")
    c.segment((s(20), 1.3), (s(20), 8.2), color=ROOM, width=1.4, dash="dashed")
    words(c, s(20), 8.55, "room, 20 °C", ROOM)
    for k, (name, glass, melt) in enumerate(TEN):
        y = 7.75 - 0.66 * k
        words(c, 0.1, y, name, pos="right")
        s.mark(c, y, glass, melt)
    c.circle((9.25, 8.55), 0.13, fill="white", color=COLD, width=1.5)
    words(c, 9.44, 8.55, "glass", COLD, "right")
    c.circle((11.95, 8.55), 0.13, fill=HOT, color=HOT, width=1.0)
    words(c, 12.13, 8.55, "melting", HOT, "right")
