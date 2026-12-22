"""F2, Chapter 6, fig:bat-hot-plate-in-section. What is under the top of a hot plate with a stirrer. A picture of the idea, not of one maker's plate."""

from _f2_06 import COLD, HOT, OIL, STEEL, bar, dish, hung, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-hot-plate-in-section", size=(FULL, 2.8), kind="drawing",
        alt="A plate cut open. Under its top is a heating wire with a small sensor beside it. Below that a motor turns a magnet with a north and a south end. "
            "On the plate stands a bath with a flask, and in the flask lies a bar that points the other way round. The dial belongs to the sensor in the plate.")
def section(c):
    c.view(-17, 17, -6.8, 11.0)
    c.rounded_rect(-9, -6.4, 9, -0.5, 0.4, fill=tint(STEEL, 0.88), width=1.0)
    c.rounded_rect(-8.4, -0.5, 8.4, 0, 0.1, fill=tint(STEEL, 0.35), width=0.9)
    for i in range(12):
        x = -7.4 + 1.35 * i
        if abs(x - 4.55) > 0.6:
            c.circle((x, -1.0), 0.28, fill=HOT, color=None)
    c.rounded_rect(4.2, -1.95, 4.9, -0.55, 0.2, fill="#0F6868", color=None)
    c.rounded_rect(-1.6, -6.0, 1.6, -3.9, 0.2, fill=tint(STEEL, 0.55), width=0.8)
    c.segment((0, -3.9), (0, -2.9), width=2.2, color=STEEL)
    c.path([(-3.0, -2.9), (0, -2.9), (0, -2.1), (-3.0, -2.1)], closed=True, fill=tint(HOT, 0.35), width=0.8)
    c.path([(0, -2.9), (3.0, -2.9), (3.0, -2.1), (0, -2.1)], closed=True, fill=tint(COLD, 0.35), width=0.8)
    c.text((-1.5, -2.5), "N", gap=0, size="small")
    c.text((1.5, -2.5), "S", gap=0, size="small")
    c.text((0, -4.95), "motor", gap=0, size="small")
    dish(c, 0, 0, r=6.4, h=5.2, level=4.2, line=OIL)
    hung(c, (0, 0.9), 250, 100, neck=3.0)
    bar(c, (0, 1.5), w=2.8)
    c.text((-0.75, 1.5), "S", gap=0, size="footnotesize")
    c.text((0.75, 1.5), "N", gap=0, size="footnotesize")
    c.circle((7.2, -4.6), 0.85, fill="white", width=0.9)
    c.segment((7.2, -4.6), (7.75, -4.1), width=1.2)
    c.path([(4.55, -1.95), (4.55, -4.6), (6.35, -4.6)], width=0.8, color="#0F6868")
    for p, q, words, pos in (((-6.05, -1.25), (-9.8, -2.2), "heating wire", "left"), ((4.95, -1.3), (9.8, -1.3), "sensor of the plate", "right"),
                             ((8.05, -4.6), (9.8, -4.6), "the dial", "right"), ((-3.05, -2.5), (-9.8, -4.2), "magnet that turns", "left"),
                             ((-1.45, 1.6), (-9.8, 3.4), "bar that follows", "left"), ((6.0, 2.4), (9.8, 3.4), "the bath: another", "right")):
        c.segment(p, q, width=0.6)
        c.text((q[0] + (0.25 if pos == "right" else -0.25), q[1]), words, pos=pos, gap=0, size="small")
    c.text((10.05, 2.2), "temperature", pos="right", gap=0, size="small")
