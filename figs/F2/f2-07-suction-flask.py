"""F2, Chapter 7, fig:cry-suction-flask. A funnel with a plate, a flask with thick walls, a trap, and a pump on a tap."""

from _f2_07 import PUSH, STEEL, falling, flask, hose, plate_funnel, pointer, tint, water_pump

from chb.figlib import FULL, figure


@figure("f2-07-suction-flask", size=(FULL, 3.15), kind="apparatus",
        alt="From left to right: a stand with a clamp that holds a thick-walled flask at its neck; on the flask a rubber ring and a cup-shaped funnel with a flat plate full of holes, a disc of "
            "paper, wet solid and liquid. A hose goes from the side arm of the flask to an empty bottle, and a second hose from the bottle to a pump under a running tap.")
def suction(c):
    c.view(-10.6, 24.2, -0.9, 18.6)
    c.segment((-7.6, 0), (-7.6, 15.5), color=STEEL, width=3.0)
    c.segment((-9.4, -0.1), (-4.9, -0.1), color=STEEL, width=4.0)
    c.segment((-7.6, 9.0), (-1.3, 9.0), color=PUSH, width=3.4)
    plate_funnel(c, (0, 10.5), wet=1.7)
    arm, _ = flask(c, (0, 0), level=2.3)
    falling(c, (0, 5.2))
    falling(c, (0, 3.7))
    # the trap
    x, w, h = 11.0, 4.6, 7.2
    c.path([(x - 0.9, h + 1.1), (x - 0.9, h), (x - w / 2, h - 0.9), (x - w / 2, 0), (x + w / 2, 0), (x + w / 2, h - 0.9), (x + 0.9, h), (x + 0.9, h + 1.1)], width=1.6)
    c.path([(x - 1.15, h + 1.7), (x + 1.15, h + 1.7), (x + 0.8, h + 0.3), (x - 0.8, h + 0.3)], closed=True, fill="#444444", color=None)
    for s, deep in ((-1, 5.6), (1, 2.7)):
        c.path([(x + s * 0.42, h - 7.2 + deep), (x + s * 0.42, h + 2.5), (x + s * 1.3, h + 2.9)], color=STEEL, width=2.4)
    out = water_pump(c, (19.6, 8.6))
    hose(c, [arm, (6.0, 8.5), (7.8, 9.0), (x - 1.3, h + 2.9)])
    hose(c, [(x + 1.3, h + 2.9), (13.4, 9.6), (15.4, 9.2), out])
    c.path([(16.6, 1.6), (17.2, 0.4), (22.0, 0.4), (22.6, 1.6)], width=1.4, color=STEEL)
    c.path([(17.0, 0.8), (22.2, 0.8)], color=tint(STEEL, 0.5), width=0.8)
    pointer(c, "clamp", (-5.0, 10.4), (-4.6, 9.2), "above", PUSH)
    pointer(c, "paper on the plate", (-3.8, 16.2), (-2.4, 12.15), "above")
    pointer(c, "side arm", (4.6, 11.4), (3.0, 9.4), "right")
    pointer(c, "thick wall", (4.6, 6.4), (2.35, 5.2), "right")
    c.text((x, 1.3), "trap", gap=0, size="small")
    pointer(c, "tap", (17.6, 14.9), (19.4, 13.3), "above")
    pointer(c, "pump", (17.4, 6.6), (19.1, 8.0), "left")
