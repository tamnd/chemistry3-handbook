"""E2, Chapter 5: the hours of three streets. Every line is a mean of measured hours of 2024."""

from _e2_05 import (
    BACK,
    COMPUTED,
    FINE,
    FULL,
    GASES,
    GREY,
    INK,
    NO,
    NO2,
    O3,
    Plot,
    day_line,
    figure,
    hours,
    mean_day,
    np,
    page,
    street,
    tint,
    words,
)

COLOURS = "real"
SUMMER = (6, 7, 8)
LA, SLC, RIV = "los-angeles", "salt-lake-city", "riverside"


@figure("e2-05-look-here-first", size=(FULL, 2.9), kind="graph",
        alt="Three curves over the 24 hours of a mean summer day, without names for the gases that make them: A has its hill of 10 ppb at 6 in the morning, B one of 17 ppb at 7, and C stays low until 8, then rises to 60 ppb at 13 h and sinks in the evening.")
def look(c):
    page(c, FULL, 2.9)
    p = hours(c, (1.4, 1.1, 13.0, 6.55), 70, (0, 20, 40, 60), "molecules in a billion molecules of air, ppb")
    c.polygon([p.at(6, 0), p.at(18, 0), p.at(18, 70), p.at(6, 70)], fill="#FEF9E7", color=None, layer=BACK)
    for key, color, _ in GASES:
        day_line(p, mean_day(LA, key, SUMMER), color, 2.2)
    for x, y, said, color in ((3.3, 4.6, "A", NO), (3.3, 19.5, "B", NO2), (15.6, 62, "C", O3)):
        p.text(x, y, rf"\textbf{{{said}}}", color)


@figure("e2-05-clock-of-a-summer-day", size=(FULL, 3.2), kind="graph",
        alt="The mean summer day in Los Angeles. NO is about 10 ppb from 5 to 7 in the morning and under 1 ppb from 14 h. Nitrogen dioxide is 17 ppb at 7 and falls to 5 in the afternoon. Ozone is 11 ppb at 5, 34 at 9, 60 at 13 and 46 at 17, and sinks at night.")
def clock_day(c):
    page(c, FULL, 3.2)
    p = hours(c, (1.4, 1.1, 13.0, 7.2), 70, (0, 10, 20, 30, 40, 50, 60, 70))
    c.polygon([p.at(5, 0), p.at(19, 0), p.at(19, 70), p.at(5, 70)], fill="#FEF9E7", color=None, layer=BACK)
    p.text(5.2, 67.5, "the sun is up", GREY, pos="right", size=FINE)
    for key, color, _ in GASES:
        day_line(p, mean_day(LA, key, SUMMER), color, 1.6, 2.2)
    p.text(3.9, 6.3, "NO", NO, pos="left")
    p.text(9.9, 19.5, "NO$_2$", NO2)
    p.text(16.4, 58, "ozone", O3, pos="right")


@figure("e2-05-ozone-against-ratio", size=(FULL, 3.2), kind="graph",
        alt="Ozone against the ratio of nitrogen dioxide to NO. A steep line for a high sun reaches 100 ppb at a ratio of 5.3, a flatter one for a sun 30 degrees high reaches 60. Seven dots for the hours from 7 to 13: at 7, 8 and 9 h they lie close to the lines, at 12 and 13 h far below them, near 60 ppb.")
def ratio(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.4, 1.15, 13.0, 7.2), (0, 7), (0, 120))
    for y in range(20, 121, 20):
        p.level(y, color=tint(GREY, 0.8), width=0.4, dash="solid")
    p.axes(range(8), range(0, 121, 20), "NO$_2$ divided by NO", "ozone, ppb")
    for j, dash in ((0.0084, "solid"), (0.0050, "dashed")):
        slope = j / 1.8e-14 / 2.4615e10
        p.points((0, min(7, 120 / slope)), (0, min(7, 120 / slope) * slope), COMPUTED, 1.7, dash)
    p.text(4.55, 113, "the ring, high sun", COMPUTED, pos="left")
    p.text(6.95, 88, "the ring, sun 30$^\\circ$ high", COMPUTED, pos="left")
    no, no2, o3 = (mean_day(LA, g[0], SUMMER) for g in GASES)
    x, y = (no2 / no)[7:14], o3[7:14]
    p.points(x, y, O3, 0.7, "dotted")
    p.dots(x, y, 3.4, O3)
    for h, u, v in zip(range(7, 14), x, y, strict=True):
        du, dv, pos = {7: (0.1, -4.5, "right"), 8: (0.1, -4.5, "right")}.get(h, (0.1, -5.5, "right"))
        p.text(u + du, v + dv, f"{h} h", O3, pos=pos, size=FINE)


def morning(name, weekdays):
    """Ozone and nitrogen dioxide from 6 to 10 h, in the hours that have both: the mean of the days."""
    when, v = street(name)
    days = {}
    for t, o, n in zip(when, v["O3_ppb"], v["NO2_ppb"], strict=True):
        if t.month in SUMMER and t.weekday() in weekdays and 6 <= t.hour < 10 and not np.isnan(o + n):
            days.setdefault(t.date(), []).append((o, n))
    return np.mean([np.mean(d, axis=0) for d in days.values()], axis=0)


@figure("e2-05-sunday", size=(FULL, 3.3), kind="graph",
        alt="Left, two stacked columns for the morning from 6 to 10 h in Los Angeles. Tuesday to Friday: 19.3 ppb of ozone and 18.4 of nitrogen dioxide, together 37.7. Sunday: 28.4 and 10.7, together 39.0. Right, ozone over the day. In Los Angeles the two lines meet at 13 h near 60 ppb, and Sunday is higher in the morning. In Riverside Sunday reaches 71 and the working days 90 ppb.")
def sunday(c):
    page(c, FULL, 3.3)
    p = Plot(c, (1.25, 1.1, 4.7, 6.6), (0, 2), (0, 45))
    p.axes((), (0, 10, 20, 30, 40), "", "ppb")
    words(c, 2.97, 7.85, r"\textbf{Los Angeles}")
    words(c, 2.97, 7.42, "6 to 10 h")
    for k, (days, said) in enumerate((((1, 2, 3, 4), "Tuesday to"), ((6,), "Sunday"))):
        o, n = morning(LA, days)
        a, b = 0.22 + k, 0.82 + k
        c.polygon([p.at(a, 0), p.at(b, 0), p.at(b, o), p.at(a, o)], fill=tint(O3, 0.62), color=O3, width=1.0)
        c.polygon([p.at(a, o), p.at(b, o), p.at(b, o + n), p.at(a, o + n)], fill=tint(NO2, 0.62), color=NO2, width=1.0)
        p.text((a + b) / 2, o / 2, f"{o:.1f}", O3, size=FINE)
        p.text((a + b) / 2, o + n / 2, f"{n:.1f}", NO2, size=FINE)
        p.text((a + b) / 2, o + n + 2.2, f"{o + n:.1f}", size=FINE)
        words(c, p.at((a + b) / 2, 0)[0], 0.8, said, size=FINE)
    words(c, p.at(0.52, 0)[0], 0.42, "Friday", size=FINE)
    words(c, 2.97, 6.98, "ozone and NO$_2$", GREY, size=FINE)
    for x0, name, said in ((5.75, LA, "Los Angeles"), (9.85, RIV, "Riverside")):
        q = hours(c, (x0, 1.1, x0 + 3.45, 6.6), 100, (0, 20, 40, 60, 80, 100), "", "hour", (0, 6, 12, 18, 24))
        words(c, x0 + 1.72, 7.85, rf"\textbf{{{said}}}")
        words(c, x0 + 1.72, 7.42, "ozone over the day, ppb")
        work, free = mean_day(name, "O3_ppb", SUMMER, (1, 2, 3, 4)), mean_day(name, "O3_ppb", SUMMER, (6,))
        day_line(q, work, O3, 1.8)
        q.points(np.arange(24) + 0.5, free, INK, 1.8, "dashed")
        if name == RIV:
            q.text(13.5, 95, "90", O3, size=FINE)
            q.text(13.5, 64.5, "71", INK, size=FINE)
        else:
            q.text(1.0, 71, "Tuesday to Friday", O3, pos="right", size=FINE)
            q.text(1.0, 42, "Sunday", INK, pos="right", size=FINE)


def two_frames(c, top, title, y0=1.1, y1=6.5):
    """Two plots of a day beside each other."""
    ticks = range(0, top + 1, 20)
    return (hours(c, (1.3, y0, 6.55, y1), top, ticks, title, xticks=(0, 6, 12, 18, 24)), hours(c, (7.95, y0, 13.2, y1), top, ticks, title, xticks=(0, 6, 12, 18, 24)))


@figure("e2-05-one-street-two-smogs", size=(FULL, 3.1), kind="graph",
        alt="Two graphs with the same scale for a street in Salt Lake City. December: NO climbs to 60 ppb at 8 h and again to 32 in the evening, while ozone stays between 6 and 24. July: NO is near zero all day, and ozone rises from 33 ppb in the early morning to 66 at 13 h.")
def one_street(c):
    page(c, FULL, 3.1)
    pair = two_frames(c, 70, "ppb")
    for p, month, said in zip(pair, (12, 7), ("December 2024", "July 2024"), strict=True):
        for key, color, _ in GASES:
            day_line(p, mean_day(SLC, key, (month,)), color, 1.9)
        words(c, (p.frame[0] + p.frame[2]) / 2 + 0.3, 7.2, rf"\textbf{{{said}}}")
    a, b = pair
    a.text(11.3, 41, "NO", NO, pos="right")
    a.text(13.2, 26.5, "ozone", O3, pos="right", size=FINE)
    a.text(1.4, 20.5, "NO$_2$", NO2, pos="right", size=FINE)
    b.text(17.8, 65, "ozone", O3, pos="right")
    b.text(9.4, 12.2, "NO$_2$", NO2, pos="right")
    c.segment(b.at(15.5, 11), b.at(15.5, 0.4), color=NO, width=0.7)
    b.text(15.5, 13.2, "NO", NO)


@figure("e2-05-problem-which-smog", size=(FULL, 3.0), kind="graph",
        alt="Two graphs, A and B, of a mean day of one town. In A NO is 72 ppb at 7 h and falls to under 3 after 13 h, while ozone stays under 45. In B there is little NO, and ozone rises from about 11 ppb at 5 h to 94 at 13 h.")
def which(c):
    page(c, FULL, 3.0)
    pair = two_frames(c, 100, "ppb", y1=6.2)
    for p, month, said in zip(pair, (12, 7), "AB", strict=True):
        for key, color, _ in GASES:
            day_line(p, mean_day(RIV, key, (month,)), color, 1.9)
        words(c, (p.frame[0] + p.frame[2]) / 2 + 0.3, 6.95, rf"\textbf{{Day {said}}}")
    a, b = pair
    a.text(9.4, 60, "NO", NO, pos="right")
    a.text(14.5, 48, "ozone", O3)
    a.text(1.0, 20, "NO$_2$", NO2, pos="right")
    b.text(16.6, 90, "ozone", O3, pos="right")
    b.text(9.6, 13.5, "NO$_2$", NO2, pos="right")
    b.text(3.8, 4.2, "NO", NO, pos="left")


@figure("e2-05-problem-two-stations", size=(FULL, 2.9), kind="graph",
        alt="Ozone over the mean day of July 2024. The line of Los Angeles rises from 13 ppb at 6 h to 59 at 13 h. The line of Riverside rises from about 20 ppb to 94 at 13 h and stays above the other one through the whole day.")
def stations(c):
    page(c, FULL, 2.9)
    p = hours(c, (1.4, 1.1, 13.0, 6.5), 100, (0, 20, 40, 60, 80, 100), "ozone, ppb")
    for name, color, r in ((LA, O3, 2.0), (RIV, COMPUTED, 2.0)):
        day_line(p, mean_day(name, "O3_ppb", (7,)), color, 1.6, r)
    p.text(16.8, 88, "Riverside, 75 km inland", COMPUTED, pos="right")
    p.text(13.2, 49, "Los Angeles", O3)
