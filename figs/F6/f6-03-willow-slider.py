"""F6, Chapter 3, fig:scp-slider. All pairs (from the air, from the water) that close the sum of the willow, and two answers on the line.
The interactive twin is interactive/willow-slider."""

from _f6_03 import GAIN, INK, LB, SLIP, TODAY, WIDE, canvas, figure, plane, say, tint

gain = GAIN * LB                                     # 74.5 kg
kept = [gain * (1 - water) / 2 / LB for water in (0.6, 0.5, 0.4)]   # what stays from the air is the carbon: half of the dry wood
assert [round(k) for k in kept] == [33, 41, 49]


@figure("f6-03-willow-slider", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A graph of pounds that stay from the water against pounds that stay from the air. A falling line joins 164 on the upright axis with 164 on the level axis: all its points close the sum. "
            "Marked are the answer of van Helmont, 0 from the air and 164 from the water, and the answer of today, 41 and 123, inside a green field from 33 to 49.")
def line(c):
    canvas(c, WIDE, 3.0)
    at = plane(c, (1.0, 1.2, 10.3, 6.7), (0, 200), (0, 200), (0, 50, 100, 150, 200), (0, 50, 100, 150, 200), "pounds that stay from the air", "pounds that stay from the water")
    c.polygon([at(kept[0], 0), at(kept[2], 0), at(kept[2], 200), at(kept[0], 200)], color=None, fill=tint(TODAY, 0.82))
    c.segment(at(0, GAIN), at(GAIN, 0), color=INK, width=1.8)
    for u, colour, words in ((0, SLIP, "van Helmont: 0 and 164"), (kept[1], TODAY, "today: 41 and 123")):
        x, y = at(u, GAIN - u)
        c.circle((x, y), 0.13, color=colour, fill=colour)
        say(c, x + (0.2 if not u else 0.35), y + (0.42 if not u else 0.3), words, pos="right", color=colour)
    say(c, *at(108, 72), "Here every sum closes.", pos="right")
    say(c, at(kept[2], 0)[0] + 0.15, at(0, 22)[1], ["enough for", "the carbon"], pos="right", color=TODAY)
