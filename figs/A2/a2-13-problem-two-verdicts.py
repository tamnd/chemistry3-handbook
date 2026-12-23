"""A2, Chapter 13, fig:wrg-two-verdicts. The 23 carbon lines of hexacyclinol printed in 2002, with the kind of each."""

from _a2_13 import CARBON, FULL, GREY, STRUT, figure, page


@figure("a2-13-problem-two-verdicts", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Two pieces of one carbon spectrum. Above, from 210 to 115 ppm: 202.9 and 192.8 with the letter 0, 142.2 with 0, 139.6 with 1, 132.5 with 0 and "
            "120.7 with 1. Below, from 80 to 15 ppm: 77.3 with 0, 75.8, 72.7, 71.5 and 61.0 with 1, 60.5 with 0, 54.5, 53.2 and 53.1 with 1, "
            "49.1 with 3, 47.8, 40.9 and 40.4 with 1, and 26.6, 26.1, 24.7 and 18.6 with 3.")
def problem_two_verdicts(c):
    page(c, FULL, 3.5)
    high = {202.9: "0", 192.8: "0", 142.2: "0", 139.6: "1", 132.5: "0", 120.7: "1"}
    low = {77.3: "0", 75.8: "1", 72.7: "1", 71.5: "1", 61.0: "1", 60.5: "0", 54.5: "1", 53.2: "1", 53.1: "1", 49.1: "3", 47.8: "1", 40.9: "1", 40.4: "1",
           26.6: "3", 26.1: "3", 24.7: "3", 18.6: "3"}
    for y0, y1, lines, left, right, ticks in ((5.6, 8.1, high, 210, 115, range(200, 119, -20)), (1.1, 4.3, low, 80, 15, range(80, 19, -10))):
        x = lambda v, left=left, right=right: 0.6 + 12.4 * (left - v) / (left - right)
        c.segment((0.4, y0), (13.2, y0), color="ink", width=0.7)
        for t in ticks:
            c.segment((x(t), y0), (x(t), y0 - 0.1), color="ink", width=0.7)
            c.text((x(t), y0 - 0.33), STRUT + str(t), size="footnotesize")
        at = sorted(lines, reverse=True)
        place = [x(v) for v in at]
        for _ in range(400):                                                   # numbers that touch move apart
            for k in range(len(place) - 1):
                miss = 0.52 - (place[k + 1] - place[k])
                if miss > 0:
                    place[k], place[k + 1] = place[k] - miss / 2, place[k + 1] + miss / 2
        rise = [0.0]
        for k in range(1, len(place)):                                         # close neighbours stand in two rows
            rise.append(0.86 if place[k] - place[k - 1] < 0.8 and rise[-1] == 0 else 0.0)
        for v, p, up in zip(at, place, rise, strict=True):
            c.segment((x(v), y0), (x(v), y0 + 0.95), color=CARBON, width=1.5)
            c.path([(x(v), y0 + 1.0), (p, y0 + 1.3), (p, y0 + 1.36 + up)], color=GREY, width=0.5)
            c.text((p, y0 + 1.55 + up), STRUT + f"{v:.1f}", size="scriptsize")
            c.text((p, y0 + 1.95 + up), STRUT + lines[v], color=CARBON)
    c.text((6.8, 0.3), STRUT + "shift of the carbon in ppm")
