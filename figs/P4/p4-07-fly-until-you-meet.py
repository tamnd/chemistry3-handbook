"""P4, Chapter 7, fig:hit-fly. The still picture of the moving figure: one molecule at 25 °C and 1 bar, eight meetings, a window of 1 µm."""

from _p4_07 import FULL, INK, KB, ONE, READY, ROOM, SHAPE, SPEED, bar, both, label, math, page

from chb.figlib import figure

H = 3.05
P0, SIZE = 1.0, 0.37
PATH = KB * ROOM / (math.sqrt(2) * math.pi * (SIZE * 1e-9) ** 2 * P0 * 1e5) * 1e9
WAY = (0.42, 1.21, 0.88, 2.35, 0.17, 0.66, 1.52, 0.80)    # in free paths, as in figure.js; the mean of the eight is 1.0
TURN = (18, 131, 262, 335, 84, 190, 301, 40)
assert round(PATH, 1) == 67.7 and abs(sum(WAY) / 8 - 1) < 0.01


@figure("p4-07-fly-until-you-meet", size=(FULL, H), kind="graph",
        alt="A window one micrometre wide with the way of one molecule: eight straight pieces of different lengths, with a dot at each meeting. The "
            "settings are a pressure of 1 bar and a diameter of 0.37 nanometres, and the free path is 68 nanometres.")
def fly_until_you_meet(c):
    page(c, FULL, H)
    x0, y0, s = 0.6, 0.75, 6.0                            # 1000 nm are 6.0 cm
    c.rounded_rect(x0, y0, x0 + s, y0 + s, 0.05, color="muted", width=0.8)
    x, y = x0 + s / 2, y0 + s / 2
    c.point((x, y), color=INK, r=2.4)
    for i, (w, a) in enumerate(zip(WAY, TURN, strict=True)):
        u, v = x + w * PATH * s / 1000 * math.cos(math.radians(a)), y + w * PATH * s / 1000 * math.sin(math.radians(a))
        c.segment((x, y), (u, v), color=ONE, width=1.2)
        c.point((u, v), color=READY if i < 7 else SHAPE, r=1.7)
        x, y = u, v
    both(c, (x0, 0.45), (x0 + s, 0.45))
    label(c, x0 + s / 2, 0.2, "1 µm", "muted", "center")
    for i, (a, b) in enumerate((("pressure", "1 bar"), ("diameter", "0.37 nm"), ("free path", f"{PATH:.0f} nm"), ("meetings in 1 ns", f"{SPEED / PATH:.0f}"))):
        yy = 6.1 - 0.75 * i
        label(c, 7.4, yy, a + r"\vphantom{gd}", "muted", size="")
        label(c, 12.9, yy, b + r"\vphantom{gd}", INK, "left", size="")
        c.segment((7.4, yy - 0.36), (12.9, yy - 0.36), color="muted", width=0.4)
    c.point((7.55, 2.6), color=INK, r=2.4)
    label(c, 7.85, 2.6, "start")
    c.point((7.55, 2.1), color=READY, r=1.9)
    label(c, 7.85, 2.1, "a meeting")
    c.point((7.55, 1.6), color=SHAPE, r=1.9)
    label(c, 7.85, 1.6, "the eighth meeting")
