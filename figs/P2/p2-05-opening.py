"""P2, Chapter 5, fig:far-opening. One sealed tube with brown gas in ice water, on the table and in hot water. A drawing."""

from _p2_05 import NO2, TUBES, ZERO_C, bath, shade, tube

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = {0: "ice water", 25: "on the table", 50: "hot water"}


@figure("p2-05-opening", size=(FULL, 2.45), kind="story",
        alt="Three drawings of one sealed glass tube with a gas. In ice water at 0 degrees Celsius the gas is pale. On the table "
            "at 25 degrees it is light brown. In hot water at 50 degrees it is dark red-brown.")
def opening(c):
    for i, (d, p, _a) in enumerate(TUBES):
        x = 5.2 * i
        if d == 25:
            c.segment((x - 1.7, -0.02), (x + 1.7, -0.02), color="muted", width=1.2)
            for dx in (-0.62, 0.62):
                c.rounded_rect(x + dx - 0.16, 0, x + dx + 0.16, 1.1, 0.05, color="muted", width=0.8, fill="white")
            c.rounded_rect(x - 0.95, 1.1, x + 0.95, 1.3, 0.05, color="muted", width=0.8, fill="white")
        else:
            bath(c, x - 1.7, 0, x + 1.7, 3.0, 2.55, *(() if d == 0 else (NO2, 0.97)))
        if d == 0:
            for dx, dy, s in ((-1.35, 2.2, 0.5), (0.75, 2.15, 0.55), (-1.2, 1.55, 0.42), (1.05, 1.5, 0.45)):
                c.rounded_rect(x + dx, dy, x + dx + s, dy + s, 0.08, color="#2B6CB0", width=0.6, fill="white")
        tube(c, x, 0.35, 0.95, 4.1, shade(p, ZERO_C + d))
        c.text((x, -0.5), WORDS[d])
        c.text((x, -1.05), f"{d} °C", color="muted")
    for x in (2.6, 7.8):
        c.arrow((x - 0.55, 3.7), (x + 0.55, 3.7), color="muted")
        c.arrow((x + 0.55, 3.4), (x - 0.55, 3.4), color="muted")
