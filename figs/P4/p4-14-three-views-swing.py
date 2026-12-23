"""P4, Chapter 14, fig:osc-three-views. The swing as a colour, as two hidden substances that take turns, and as a record."""

from _p4_14 import BRAKE, FORMED, FULL, HIDDEN, beaker, card, frame, page, stops, stretch, tint, trace

from chb.figlib import figure


@figure("p4-14-three-views-swing", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Three pictures. Left, one vessel three times: pale, dark, pale again. Middle, two boxes in a ring: a helper H and a brake B. The helper "
            "makes more of itself and, later, more of the brake; the brake takes the helper away. Right, a voltage against the time over 24 seconds "
            "with sharp peaks at equal distances.")
def views(c):
    page(c, FULL, 2.5)
    for x, words in ((1.95, "what you see"), (6.6, "what takes turns"), (11.3, "what you write")):
        c.text((x, 6.05), words, pos="center", color="muted")
    for x in (4.0, 9.0):
        c.segment((x, 0.3), (x, 6.2), color="light", width=0.6)
    for y, k, words in ((4.35, 0.9, "now"), (2.45, 0.1, "3 s later"), (0.55, 0.9, "3 s later")):
        beaker(c, 1.1, y, 1.2, 1.35, fill=tint(FORMED, k))
        c.text((1.95, y + 0.55), words, pos="right", gap=0)
    for x, name, words, col in ((5.35, "H", "the helper", HIDDEN), (7.85, "B", "its brake", BRAKE)):
        card(c, x - 0.95, 2.5, x + 0.95, 3.7, col, tint(col, 0.9))
        c.label((x, 3.36), "\\mathrm{" + name + "}", pos="center", color=col)
        c.text((x, 2.84), words, pos="center", color=col)
    c.path([(4.9, 3.8), (4.7, 4.6), (5.35, 4.95), (6.0, 4.6), (5.8, 3.8)], color=HIDDEN, width=1.2, arrow="->", smooth=True)
    c.text((6.15, 5.2), "makes more of itself", pos="center", color=HIDDEN)
    c.path([(6.05, 3.8), (6.6, 4.15), (7.3, 4.15), (7.8, 3.8)], color="muted", width=1.2, arrow="->", smooth=True)
    c.text((7.75, 4.45), "later", pos="center", color="muted")
    stops(c, [(7.6, 2.4), (6.95, 1.95), (6.25, 1.95), (5.65, 2.36)])
    c.text((6.6, 1.5), "takes it away", pos="center", color=BRAKE)
    t, v = stretch(1, 600, 624)
    f = frame(c, (0, 24), (550, 750), (10.05, 1.2, 12.8, 4.9))
    f.axes("t", "U", "s", "mV", xticks=(0, 12, 24), yticks=(550, 650, 750), over=0.2)
    trace(c, f, t - 600, v, color=FORMED, width=1.2)
