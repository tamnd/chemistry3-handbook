"""P4, Chapter 8, fig:pas-story-1935. Dates of the pass on a line of time."""

from _p4_08 import FULL, INK, PASS, SMALL, WAY, page, text

from chb.figlib import figure

H = 2.4
DATES = ((1921, 1.3, "Daniels and Johnston", "constants at five temperatures", 1), (1935, 4.0, "Eyring", "the count at the top", -1), (1935, 4.0, "Evans and Polanyi", "the transition state method", 1),
         (1940, 5.3, "Kramers", "friction at the top", -2), (1965, 8.4, "Schulz and Le Roy", r"H + H$_2$ in a flask", 1), (1996, 11.6, "Boothroyd and others", r"the surface of H$_3$", -1))


@figure("p4-08-story-1935", size=(FULL, H), kind="story",
        alt="A line of time from 1920 to 2000 with six marks. 1921, Daniels and Johnston, constants at five temperatures. 1935, Eyring, the count at the top. 1935, Evans and Polanyi, the transition state method. 1940, "
            "Kramers, friction. 1965, Schulz and Le Roy, hydrogen in a flask. 1996, Boothroyd and others, the surface.")
def story(c):
    page(c, FULL, H)

    def at(year):
        return 1.5 + (year - 1920) * 0.135
    y = 3.1
    c.arrow((0.6, y), (13.2, y), color=INK, width=1.2)
    for t in range(1920, 2001, 20):
        c.segment((at(t), y - 0.1), (at(t), y + 0.1), color=INK, width=0.8)
    for year, _, who, what, level in DATES:
        x = at(year)
        up = level > 0
        far = {1: 1.0, -1: 0.75, -2: 1.95}[level]
        if year == 1921:
            far = 2.1
        y1 = y + (far if up else -far)
        k = PASS if year == 1935 else INK
        c.segment((x, y), (x, y1), color=k, width=0.8)
        c.circle((x, y), 0.1, n=30, color=k, fill=k)
        side = "right" if year != 1996 else "left"
        dx = 0.08 if side == "right" else -0.08
        a, b = (y1 + 0.42, y1) if up else (y1, y1 - 0.42)
        if year == 1935 and not up:
            side, dx = "left", -0.08
        text(c, x + dx, a - (0.1 if not up else 0), f"{year} {who}", k, side, gap=0, size=SMALL)
        text(c, x + dx, b - (0.1 if not up else 0), what, WAY, side, gap=0, size=SMALL)
