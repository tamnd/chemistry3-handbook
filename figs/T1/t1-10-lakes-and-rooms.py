"""T1, Chapter 10, Section 3. Content, flow and mean time of five boxes, on a scale from hours to centuries."""

from _t1_10 import FULL, GREY, WATER, dot, figure, math, page, words

H = 3.2
HOUR = 1 / 24                                                                 # all in days
ROWS = (("a small room, air", "50 m³", "30 m³/h", 50 / 30 * HOUR, "1.7 hours"), ("the air of the Earth, water", "12,500 km³", "505,000 km³/year", 9, "9 days"),
        ("your body, water", "all of it", "a tenth a day", 10, "10 days"), ("Lake Erie", "484 km³", "186 km³/year", 2.6 * 365.25, "2.6 years"),
        ("Lake Superior", "12,100 km³", "63 km³/year", 191 * 365.25, "191 years"))
assert round(484 / 186, 1) == 2.6 and abs(12100 / 63 - 191) < 1.5 and abs(505000 * 9 / 365 - 12500) < 60


@figure("t1-10-lakes-and-rooms", size=(FULL, H), kind="graph",
        alt="Five rows with content, flow and mean time, and a dot for the mean time on a logarithmic scale from one hour to a thousand years. The air of a small room: 50 cubic metres, 30 an hour, 1.7 hours. The water in the air of the Earth: 12500 cubic kilometres, 505000 a year, 9 days. The water of your body: a tenth a day, 10 days. Lake Erie: 484 cubic kilometres, 186 a year, 2.6 years. Lake Superior: 12100 cubic kilometres, 63 a year, 191 years.")
def way(c):
    page(c, FULL, H)
    x0, x1 = 7.9, 13.1
    lo, hi = math.log10(HOUR), math.log10(1000 * 365.25)

    def place(days):
        return x0 + (x1 - x0) * (math.log10(days) - lo) / (hi - lo)

    for x, t in ((4.35, "content"), (6.55, "flow"), (10.5, "mean time")):
        words(c, x, 7.65, t, colour=GREY)
    for k, (name, content, flow, days, says) in enumerate(ROWS):
        y = 6.75 - 1.05 * k
        words(c, 0.15, y, name if len(name) < 20 else [name.split(", ")[0] + ",", name.split(", ")[1]], pos="right")
        words(c, 4.35, y, content)
        words(c, 6.55, y, flow if not flow.startswith("505") else ["505,000", "km³/year"])
        c.segment((x0, y), (x1, y), color="light", width=0.7)
        dot(c, (place(days), y), WATER, 0.13)
        words(c, place(days), y + 0.36, says, colour=WATER)
    c.segment((x0, 1.7), (x1 + 0.1, 1.7), width=1.0)
    for k in range(7):
        d = HOUR * 10 ** k
        c.segment((place(d), 1.7), (place(d), 7.2), color="light", width=0.5)
    for d, t in ((HOUR, "1 h"), (1, "1 day"), (30.44, "1 month"), (365.25, "1 year"), (36525, "100 years")):
        c.segment((place(d), 1.55), (place(d), 1.8), width=1.2)
        words(c, place(d), 1.25 if t not in ("1 month",) else 0.85, t)
