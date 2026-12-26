"""F6, Chapter 14, fig:wim-pockels. The trough with the sliding strip, simplified after the descriptions, and what is known of it."""

from _f6_14 import FULL, GREY, INK, SOURCE, arrow, figure, math, page, say, tint

METAL, WATER = "#6B7280", "#DBEAFE"


@figure("f6-14-pockels-at-the-sink", size=(FULL, 2.3), aspect="auto", kind="apparatus",
        alt="A long flat trough full of water, about 70 centimetres long and 5 wide. A strip of metal lies across it, and an arrow shows that it slides along. On the right a small disk hangs from one arm of a balance and touches the water. On the other arm stands a pan with a weight.")
def trough(c):
    page(c, FULL, 2.3)
    x0, x1, y, dx, dy = 0.8, 10.6, 1.45, 1.5, 0.75
    top = [(x0, y), (x1, y), (x1 + dx, y + dy), (x0 + dx, y + dy)]
    c.polygon([(x0, y), (x1, y), (x1, y - 0.45), (x0, y - 0.45)], color=METAL, fill=tint(METAL, 0.6), width=1.4)
    c.polygon([(x1, y), (x1 + dx, y + dy), (x1 + dx, y + dy - 0.45), (x1, y - 0.45)], color=METAL, fill=tint(METAL, 0.45), width=1.4)
    c.polygon(top, color=METAL, fill=WATER, width=1.6)
    s = 5.0
    c.polygon([(x0, y), (s, y), (s + dx, y + dy), (x0 + dx, y + dy)], color=None, fill="#BFDBFE", width=0)
    c.polygon(top, color=METAL, fill=None, width=1.6)
    c.polygon([(s - 0.1, y - 0.08), (s + 0.22, y - 0.08), (s + 0.22 + dx * 1.1, y + dy * 1.1 - 0.08), (s - 0.1 + dx * 1.1, y + dy * 1.1 - 0.08)], color=INK, fill="#9CA3AF", width=1.1)
    arrow(c, (6.75, 2.6), (8.0, 2.6), SOURCE, 1.8)
    say(c, 6.6, 3.15, "a strip of metal that slides", color=SOURCE)
    say(c, 2.5, 2.6, "surface of the water", color=GREY)
    c.segment((2.5, 2.4), (2.7, 1.9), color=GREY, width=0.8)
    # the balance stands behind the trough
    p, h = 11.1, 4.75
    c.segment((p, 2.55), (p, h), color=INK, width=2.0)
    c.segment((p - 1.5, h), (p + 1.5, h), color=INK, width=2.0)
    c.circle((p, h), 0.09, color=INK, fill=INK)
    c.segment((p - 1.5, h), (p - 1.5, 1.93), color=INK, width=0.9)
    c.polygon([(p - 1.5 + 0.3 * math.cos(math.pi * k / 18), 1.86 + 0.11 * math.sin(math.pi * k / 18)) for k in range(36)], color=INK, fill="white", width=1.2)
    for q in (-0.35, 0.35):
        c.segment((p + 1.5, h), (p + 1.5 + q, 3.55), color=INK, width=0.8)
    c.segment((p + 1.05, 3.55), (p + 1.95, 3.55), color=INK, width=1.8)
    c.polygon([(p + 1.35, 3.57), (p + 1.65, 3.57), (p + 1.62, 3.9), (p + 1.38, 3.9)], color=INK, fill=GREY, width=0.8)
    c.segment((p - 0.45, 2.5), (p + 0.45, 2.5), color=INK, width=2.4)
    say(c, 9.35, 4.2, "balance", pos="left", color=GREY)
    say(c, 9.35, 3.75, "small disk on the water", pos="left", color=GREY)
    c.segment((9.4, 3.65), (9.55, 2.05), color=GREY, width=0.7)
    c.segment((x0, 0.72), (x1, 0.72), color=GREY, width=0.9, arrow="<->")
    say(c, (x0 + x1) / 2, 0.42, "about 70 cm long, 5 cm wide and 2 cm deep", color=GREY)
