"""M2, Chapter 14, fig:flp-buttons. The tale of the tin buttons, and three things that speak against it. The times are from the page on tin pest."""

from _m2_14 import (
    BAD,
    COLD,
    FULL,
    HOT,
    MARK,
    PALE,
    arrow,
    figure,
    math,
    page,
    say,
    tint,
)

BONE, BRASS, TIN = "#E8DCC0", "#D9A441", "#AEB6BF"


def button(c, x, y, r, ink):
    c.circle((x, y), r, color="ink", width=1.0, fill=ink)
    c.circle((x, y), 0.76 * r, color="ink", width=0.5, fill=ink)
    for a in (45, 135, 225, 315):
        c.circle((x + 0.3 * r * math.cos(math.radians(a)), y + 0.3 * r * math.sin(math.radians(a))), 0.1 * r, color=None, fill="ink", layer=MARK)


@figure("m2-14-buttons-of-an-army", size=(FULL, 2.6), kind="drawing",
        alt="Left, the tale: a coat with four buttons, one of them falling to grey powder. In the middle three buttons: bone for most men, brass for officers, tin in some regiments. "
            "Right two bars of time: the campaign of 1812 lasted less than 9 months, and pure tin in the cold needed about 18 months.")
def buttons(c):
    page(c, FULL, 2.6)
    say(c, 1.9, 6.2, r"\textit{the tale}", color=PALE)
    coat = "#334E7A"
    c.polygon([(0.75, 1.3), (0.95, 4.6), (1.5, 5.4), (2.3, 5.4), (2.85, 4.6), (3.05, 1.3)], color="ink", width=1.0, fill=tint(coat, 0.35))
    c.polygon([(1.5, 5.4), (1.9, 4.75), (2.3, 5.4)], color="ink", width=1.0, fill="white")
    c.segment((1.9, 4.75), (1.9, 1.3), color="ink", width=0.9)
    for y in (4.2, 3.4, 1.8):
        button(c, 2.2, y, 0.21, TIN)
    for k in range(26):
        a, b = 2.2 + 0.26 * math.sin(2.4 * k) * (k / 26) ** 0.5, 2.62 + 0.2 * math.cos(2.4 * k) * (k / 26) ** 0.5
        c.circle((a, b - 0.012 * k), 0.028, color=None, fill="ink", layer=MARK)
    say(c, 1.9, 0.75, "buttons fall to powder")
    say(c, 6.35, 6.2, r"\textit{the buttons}", color=PALE)
    for y, ink, a, b in ((4.85, BONE, "bone", "most men"), (3.4, BRASS, "brass", "officers"), (1.95, TIN, "tin", "some regiments")):
        button(c, 5.2, y, 0.48, ink)
        say(c, 6.0, y, a, b, pos="right")
    say(c, 10.95, 6.2, r"\textit{the time}", color=PALE)
    x0, month = 8.95, 0.205
    for y, n, ink, a in ((4.65, 9, COLD, "the campaign: under 9 months"), (3.15, 18, HOT, "pure tin: about 18 months")):
        c.rounded_rect(x0, y - 0.22, x0 + n * month, y + 0.22, 0.02, color="ink", width=0.8, fill=tint(ink, 0.45))
        say(c, x0, y + 0.52, a, pos="right")
    arrow(c, (x0, 2.2), (x0 + 20.6 * month, 2.2), "ink", 0.9)
    for m in (0, 6, 12, 18):
        c.segment((x0 + m * month, 2.12), (x0 + m * month, 2.28), color="ink", width=0.9)
        say(c, x0 + m * month, 1.82, str(m))
    say(c, x0 + 9 * month, 1.3, "months")
    say(c, 9.0, 0.6, "and no survivor wrote of it", color=BAD)
