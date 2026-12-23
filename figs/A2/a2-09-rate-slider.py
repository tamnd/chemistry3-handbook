"""A2, Chapter 9, fig:exh-slider. One moment of the moving figure: two places 120 Hz apart and 100 jumps in a second."""

from _a2_09 import FULL, GREY, PROTON, STRUT, WRONG, figure, math, melted, page

APART, RATE = 120, 100
assert round(math.pi * APART / math.sqrt(2)) == 267


def slider(c, x0, x1, y, at, words, value):
    """A slider with its knob at the share `at` of its way."""
    c.segment((x0, y), (x1, y), color=GREY, width=2.2)
    c.circle((x0 + at * (x1 - x0), y), 0.15, color=PROTON, fill=PROTON)
    c.text((x0, y + 0.42), STRUT + words, pos="right", gap=0)
    c.text((x1, y + 0.42), STRUT + value, pos="left", gap=0, color=PROTON)


@figure("a2-09-rate-slider", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A curve with two broad hills that lean to each other, between dashed lines 120 Hz apart. Beside it two sliders: jumps in a second, 100, and "
            "distance of the lines, 120 Hz. Under them stands: stay at one place, 10 ms; jumps divided by distance, 0.83; melting point, find it.")
def rate(c):
    page(c, FULL, 2.6)
    x0, x1, span = 0.3, 7.7, 150
    for hz in (60, -60):
        x = x0 + (span - hz) / (2 * span) * (x1 - x0)
        c.segment((x, 1.2), (x, 6.3), color=GREY, width=0.8, dash="dashed")
    c.segment((x0, 1.2), (x1, 1.2), color="ink", width=0.6)
    melted(c, (x0, x1, 1.2, 5.9), APART, RATE, 1.0, span, width=1.5)
    for hz in (100, 50, 0, -50, -100):
        x = x0 + (span - hz) / (2 * span) * (x1 - x0)
        c.tick((x, 1.2), (0, 1), length=5)
        c.text((x, 0.88), STRUT + f"${hz}$", color="mutedtext")
    c.text(((x0 + x1) / 2, 0.3), STRUT + "distance from the middle in Hz")
    slider(c, 8.3, 13.1, 5.3, 0.47, "jumps in a second", "100")
    slider(c, 8.3, 13.1, 3.9, 0.55, "distance of the lines", "120 Hz")
    c.text((8.3, 2.7), STRUT + "stay at one place: 10 ms", pos="right", gap=0)
    c.text((8.3, 2.15), STRUT + "jumps : distance = 0.83", pos="right", gap=0)
    c.text((8.3, 1.6), STRUT + "melting point: find it", pos="right", gap=0, color=WRONG)
