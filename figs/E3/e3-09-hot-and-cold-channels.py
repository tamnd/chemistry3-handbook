"""E3, Chapter 9, fig:nos-channels. The channel for heat and the channel for cold, each with its two keys."""

from _e3_09 import (
    COLD,
    FULL,
    GREY,
    HOT,
    ball,
    channel,
    chip,
    figure,
    ion,
    page,
    panel,
    wall,
    words,
)


@figure("e3-09-hot-and-cold-channels", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two pieces of the wall of a nerve end, each with an open channel and plus signs that go through it. The left channel, TRPV1, "
            "is opened by more than 43 degrees or by capsaicin and reports hot. The right one, TRPM8, is opened by less than about 20 "
            "degrees or by menthol and reports cold.")
def channels(c):
    page(c, FULL, 2.7)
    for x, name, color, heat, guest, says in ((3.4, "TRPV1", HOT, "above 43 °C", "capsaicin", "hot"), (10.06, "TRPM8", COLD, "below about 20 °C", "menthol", "cold")):
        panel(c, x - 3.2, 0.15, x + 3.2, 6.05, GREY, 0.97)
        words(c, x, 6.42, name, color=color)
        chip(c, x - 1.68, 5.4, heat, color, wide=2.75)
        chip(c, x + 1.75, 5.4, guest, color, wide=2.3)
        words(c, x + 0.15, 5.4, "or")
        for dx in (-1.6, 1.75):
            c.path([(x + dx, 5.05), (x + 0.48 * (1 if dx > 0 else -1), 3.95)], color=color, width=1.5, arrow="->")
        ball(c, x + 0.62, 3.75, 0.11, color)
        wall(c, x - 3.05, x + 3.05, 2.9, 0.5, gaps=((x - 0.48, x + 0.48),))
        channel(c, x, 2.9, 0.5, color=color)
        c.path([(x, 4.2), (x, 2.45)], color=color, width=1.5, arrow="->")
        for dx, dy in ((0.0, 4.5), (-0.55, 2.2), (0.6, 2.1)):
            ion(c, x + dx, dy, "+", color, 0.2)
        words(c, x, 1.4, f"to the brain: {says}", color=color)
        words(c, x - 3.0, 0.5, "inside the nerve end", "right", "mutedtext")
