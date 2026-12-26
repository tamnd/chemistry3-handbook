"""O3, Chapter 6: opening two lines."""

from _o3_06 import IN, OUT, axes, measured, np, page, pressed, warmed, words

from chb.figlib import FULL, figure


@figure("o3-06-opening-two-lines", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two graphs of one reaction with a rate constant on an axis of powers. Left: three points at 15, 25 and 40 degrees Celsius rise "
            "from 0.011 to 0.041, nearly on a line. Right: eight points between the pressure of the air and 260 megapascal rise from 0.019 "
            "to 0.2, nearly on a line.")
def opening_two_lines(c):
    page(c, FULL, 2.3)
    t, k = warmed()
    p, q = pressed()
    log = np.log10
    left = axes(c, (1.4, 6.2, 1.15, 4.85), (10, 45), (log(0.008), log(0.3)), [15, 25, 40], [log(v) for v in (0.01, 0.03, 0.1, 0.3)],
                "temperature, °C", "$k$, L/(mol s)", ywords=["0.01", "0.03", "0.1", "0.3"])
    right = axes(c, (8.3, 13.1, 1.15, 4.85), (-10, 280), (log(0.008), log(0.3)), [0, 100, 200], [log(v) for v in (0.01, 0.03, 0.1, 0.3)],
                 "pressure, MPa", "$k$, L/(mol s)", ywords=["0.01", "0.03", "0.1", "0.3"])
    for at, u, v, colour, room in ((left, np.array(t), log(k), OUT, (12, 43)), (right, p, log(q), IN, (-5, 270))):
        b, a = np.polyfit(u, v, 1)
        c.segment(at(room[0], a + b * room[0]), at(room[1], a + b * room[1]), color=colour, width=1.0)
        for x, y in zip(u, v):
            measured(c, *at(x, y))
    words(c, 3.8, 4.55, "somebody warms it", OUT)
    words(c, 10.2, 4.55, "somebody presses it", IN)
