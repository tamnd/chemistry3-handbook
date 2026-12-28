"""E3, Chapter 4, fig:egg-opening. The same egg white in five glasses that were held at five temperatures. It is a drawing, not a photograph."""

from _e3_04 import FULL, GREY, INK, PLATE, figure, glass, page, tint, way, words

LOOK = ((55, "clear", "liquid", "#EEF4F0"), (61, "cloudy", "liquid", "#E8ECEE"), (68, "weak", "jelly", "#F1F2F3"), (76, "soft", "solid", "#F8F8F7"), (82, "firm", "solid", "white"))


@figure("e3-04-opening-five-eggs", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Five glasses in a row with the same amount of egg white. At 55 degrees Celsius it is a clear liquid, at 61 cloudy, at "
            "68 a weak jelly that sags, at 76 a soft solid and at 82 a firm white solid from which a piece has been cut.")
def five(c):
    page(c, FULL, 2.3)
    for k, (t, one, two, fill) in enumerate(LOOK):
        x = 1.45 + 2.65 * k
        glass(c, x, 1.75, 1.8, 2.4, 0.62, tint("#0369A1", 0.93) if k == 0 else fill)
        if k == 0:
            c.path([(x - 0.35, 4.6), (x - 0.1, 2.1)], color=GREY, width=1.6)
        if k == 1:
            for u, v, r in ((-0.4, 2.3, 0.16), (0.1, 2.75, 0.2), (0.45, 2.2, 0.14), (-0.15, 2.05, 0.12), (-0.5, 2.9, 0.12), (0.55, 2.95, 0.11)):
                c.circle((x + u, v), r, color=None, fill="#CBD1D6", layer=PLATE)
        if k == 2:
            c.path([(x - 0.86, 3.42), (x - 0.4, 3.0), (x + 0.4, 3.0), (x + 0.86, 3.42)], color=INK, width=1.0)
            c.path([(x - 0.82, 2.55), (x - 0.4, 2.4), (x + 0.4, 2.4), (x + 0.82, 2.55)], color=GREY, width=0.7)
        if k == 3:
            c.path([(x - 0.86, 3.3), (x, 3.38), (x + 0.86, 3.3)], color=INK, width=1.3)
        if k == 4:
            c.polygon([(x - 0.8, 1.87), (x + 0.8, 1.87), (x + 0.86, 3.24), (x + 0.3, 3.24), (x + 0.3, 2.6), (x - 0.3, 2.6), (x - 0.3, 3.24), (x - 0.86, 3.24)], color=INK, fill="white", width=1.5)
            c.polygon([(x - 0.3, 3.75), (x + 0.3, 3.75), (x + 0.3, 4.4), (x - 0.3, 4.4)], color=INK, fill="white", width=1.5)
        words(c, x, 5.05, f"{t} °C")
        words(c, x, 1.25, one)
        words(c, x, 0.8, two)
    way(c, (3.3, 0.3), (12.1, 0.3), color=GREY)
    words(c, 1.45, 0.3, "held warmer")
