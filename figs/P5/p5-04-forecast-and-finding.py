"""P5, Chapter 4, fig:shk-forecast. Two lines are taken, two are foretold, for two gases, and compared with the lists."""

from _p5_04 import (
    BACK,
    FULL,
    GREY,
    SHAKE,
    TURN,
    figure,
    line,
    page,
    places,
    say,
    says,
    tint,
    two_lines,
)

H = 2.35


@figure("p5-04-forecast-and-finding", size=(FULL, H), kind="drawing",
        alt="A table for hydrogen chloride and carbon monoxide. The lines for one and two steps are taken. The forecasts for three and four steps are 8346.0 and 10,920.0 for hydrogen chloride and 6350.4 and 8414.2 for carbon monoxide. The lines are found at 8346.8 and 10,922.8, and at 6350.4 and 8414.5.")
def draw(c):
    page(c, FULL, H)
    for k, (gas, name, colour) in enumerate((("HCl", "hydrogen chloride", TURN), ("CO", "carbon monoxide", SHAKE))):
        x = 1.35 + 6.2 * k
        found = places(gas)
        w, a = two_lines(*(round(p, 2) for p in found[:2]))
        say(c, x + 2.6, 5.55, name, pos="center", size="normalsize", color=colour)
        for dx, head in ((0.75, "taken"), (2.6, "forecast"), (4.5, "found")):
            say(c, x + dx, 4.95, head, pos="center", color="mutedtext")
        for n in range(1, 5):
            y = 5.15 - 0.8 * n + 0.05
            if n % 2:
                c.polygon([(x - 0.2, y - 0.4), (x + 5.4, y - 0.4), (x + 5.4, y + 0.4), (x - 0.2, y + 0.4)], color=tint(GREY, 0.9), width=0, fill=tint(GREY, 0.92), layer=BACK)
            if n < 3:
                say(c, x + 0.75, y, f"{found[n - 1]:{",.1f" if found[n - 1] >= 10000 else ".1f"}}", pos="center", size="normalsize")
                words = "from these two" if n == 1 else "come both constants"
                say(c, x + 3.55, y, words, pos="center", color=GREY)
            else:
                say(c, x + 2.6, y, f"{line(w, a, n):{",.1f" if line(w, a, n) >= 10000 else ".1f"}}", pos="center", size="normalsize", color=colour)
                say(c, x + 4.5, y, f"{found[n - 1]:{",.1f" if found[n - 1] >= 10000 else ".1f"}}", pos="center", size="normalsize")
                c.arrow((x + 3.3, y), (x + 3.75, y), color=GREY, width=0.8, both=True)
    for n in range(1, 5):
        say(c, 0.1, 5.2 - 0.8 * n, f"{n} step" + ("s" if n > 1 else ""))
    says(c, 13.3, 0.85, "calculated, in cm⁻¹")
