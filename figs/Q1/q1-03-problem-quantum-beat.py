"""Q1, Chapter 3, fig:ope-problem-quantum-beat. The brightness of an invented light after a flash: a swing of 120 fs that fades."""

from _q1_03 import INK, KINETIC, W90, frame, math, page, text

from chb.figlib import figure

H = 2.1
BEAT, FADE, LIFE = 120.0, 260.0, 900.0
LIGHT = lambda t: math.exp(-t / LIFE) * (0.55 + 0.45 * math.exp(-((t / FADE) ** 2) / 2) * math.cos(2 * math.pi * t / BEAT))


@figure("q1-03-problem-quantum-beat", size=(W90, H), kind="graph",
        alt="A curve over the time from 0 to 800 femtoseconds. It starts at one and goes up and down, with tops near 120, 240, 360, 480 and 600 femtoseconds. The swings get smaller, and at the end only a slow fall is left.")
def beat(c):
    page(c, W90, H)
    f = frame(c, (0, 820), (0, 1.08), (1.0, 1.15, 11.0, 4.7))
    f.axes("", "", "", "", xticks=(0, 120, 240, 360, 480, 600, 720), yticks=(0, 0.5, 1), over=0.25, grid=True)
    f.curve(LIGHT, 0, 800, color=KINETIC, width=1.8, n=500)
    text(c, 1.0, 5.05, "brightness, highest value 1", KINETIC, "right", gap=0)
    text(c, 6.0, 0.3, "time after the flash, fs", INK)
