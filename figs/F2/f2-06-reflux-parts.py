"""F2, Chapter 6, fig:bat-reflux-parts. An apparatus in which a liquid boils and comes back, with the name of each part."""

from _f2_06 import HOT, OIL, WATER_IN, bar, condenser, dish, heater_plate, hung, jack, probe, rack

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-reflux-parts", size=(FULL, 3.6), kind="apparatus",
        alt="A round flask with a liquid and a stirring bar hangs in an oil bath on a plate, and the plate stands on a lifting table. On the flask stands a condenser. Cooling water goes in at its "
            "lower arm and out at its upper arm. The top is open. Two clamps on one stand hold the flask and the condenser. A probe goes from the plate into the bath. The ring stands in the lowest third.")
def parts(c):
    c.view(-20, 20, -1.0, 36.6)
    jack(c, 1.0, 0, 4.4, w=10)
    heater_plate(c, 1.0, 7.0, w=12, h=2.6)
    dish(c, 1.0, 7.0, r=5.6, h=5.0, level=4.0, line=OIL)
    p = hung(c, (1.0, 8.0), 250, 100, neck=3.6, vapour=HOT)
    mouth = float(p.port("mouth")[1]) if hasattr(p, "port") else 18.0
    k = condenser(c, (1.0, mouth), length=13.0, height=0.27, side=1)
    bar(c, (1.0, 8.6), w=2.4)
    probe(c, (5.6, 8.4), (7.4, 15.0), (7.0, 5.6))
    rack(c, -8.4, 0, 35.0, holds=[(0.0, mouth - 2.0), (-0.4, k["low"] + 9.0)], foot=(-1.6, 11.0))
    for s, words, y in (("in", "cooling water in", 0), ("out", "cooling water out", 0)):
        x0, y0 = k[s]
        if s == "in":
            c.path([(x0 + 3.4, y0), (x0 + 0.2, y0)], arrow="->", width=1.8, color=WATER_IN)
        else:
            c.path([(x0 + 0.2, y0), (x0 + 3.4, y0)], arrow="->", width=1.8, color=WATER_IN)
        c.text((x0 + 3.9, y0 + y), words, pos="right", gap=0, size="small", color=WATER_IN)
    top = k["top"]
    right = (((top[0] + 0.6, top[1] - 0.1), 34.9, "open to the air"), ((1.6, k["ring"]), k["ring"] + 0.6, "the ring"), ((5.6, 12.8), 13.6, "sensor in the bath"),
             ((6.6, 10.2), 10.8, "bath"), ((2.0, 8.5), 8.2, "stirring bar"), ((7.0, 4.9), 5.2, "plate"), ((5.6, 2.2), 2.2, "lifting table"))
    for p0, y, words in right:
        c.segment(p0, (9.6, y), width=0.6)
        c.text((9.9, y), words, pos="right", gap=0, size="small")
    left = (((-0.3, k["low"] + 5.0), k["low"] + 5.0, "condenser"), ((-4.6, k["low"] + 9.0), k["low"] + 9.0, "clamp"), ((-4.6, mouth - 2.0), mouth - 0.6, "clamp"), ((-1.6, 13.6), 12.0, "flask, half full at most"), ((-8.4, 6.0), 6.0, "stand"))
    for p0, y, words in left:
        c.segment(p0, (-10.0, y), width=0.6)
        c.text((-10.3, y), words, pos="left", gap=0, size="small")
