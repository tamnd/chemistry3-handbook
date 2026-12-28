"""E3, Chapter 8. The error that brown means spoiled."""

from _e3_08 import BRIGHT, BROWN, FULL, GREY, INK, PURPLE, WRONG, bent, cross, figure, oxygen, page, panel, swatch, words


@figure("e3-08-error-brown-is-spoiled", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, crossed out: a rule with red as new and brown as old. Right, two pairs: the colour hangs on oxygen, and the "
             "microbes hang on time and warmth.")
def error_brown_is_spoiled(c):
    page(c, FULL, 2.6)
    panel(c, 0.3, 0.3, 5.9, 5.8)
    panel(c, 6.6, 0.3, 13.15, 5.8)
    words(c, 3.1, 6.2, "the error")
    words(c, 9.9, 6.2, "what holds")
    swatch(c, 1.7, 3.6, BRIGHT, 1.6, 0.9)
    swatch(c, 4.5, 3.6, BROWN, 1.6, 0.9)
    words(c, 1.7, 2.7, "new")
    words(c, 4.5, 2.7, "old")
    bent(c, (2.6, 3.6), (3.6, 3.6), 0.0, INK)
    cross(c, 3.1, 3.4, 1.7)
    words(c, 8.1, 5.1, "colour")
    for x, color in ((7.4, PURPLE), (8.1, BRIGHT), (8.8, BROWN)):
        swatch(c, x, 4.4, color, 0.6, 0.55)
    bent(c, (10.6, 4.4), (9.35, 4.4), 0.0, INK)
    oxygen(c, 11.1, 4.75, 0.14, 20)
    oxygen(c, 11.8, 4.45, 0.14, 100)
    words(c, 11.4, 3.85, "oxygen")
    words(c, 8.1, 2.5, "microbes")
    for x, y in ((7.5, 1.75), (7.9, 1.35), (8.2, 1.85), (8.6, 1.45), (8.75, 1.95), (7.35, 1.2), (8.25, 1.1)):
        c.ellipse((x, y), 0.17, 0.09, fill="#A7C49A", color=INK, width=0.7) if hasattr(c, "ellipse") else c.circle((x, y), 0.1, fill="#A7C49A", color=INK, width=0.7)
    bent(c, (10.6, 1.6), (9.35, 1.6), 0.0, INK)
    c.circle((11.0, 1.75), 0.34, fill="white", color=INK, width=1.1)
    c.segment((11.0, 1.75), (11.0, 1.99), color=INK, width=1.1)
    c.segment((11.0, 1.75), (11.16, 1.66), color=INK, width=1.1)
    c.rounded_rect(11.75, 1.5, 11.93, 2.15, 0.09, fill="white", color=INK, width=1.0)
    c.circle((11.84, 1.42), 0.17, fill="#B91C1C", color=INK, width=1.0)
    words(c, 11.4, 0.85, "time, warmth")
