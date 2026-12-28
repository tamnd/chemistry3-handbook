"""E3, Chapter 8. The error that the red juice is blood."""

from _e3_08 import BRIGHT, FILL, FULL, GREY, INK, IRON, MARK, WATER, cross, figure, page, panel, tint, words


@figure("e3-08-error-juice-is-blood", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, crossed out: a drop of juice with red blood cells. Right, a drop of water with single molecules of "
             "myoglobin that come from the cells of the muscle.")
def error_juice_is_blood(c):
    page(c, FULL, 2.6)
    panel(c, 0.3, 0.3, 5.9, 5.8)
    panel(c, 6.6, 0.3, 13.15, 5.8)
    words(c, 3.1, 6.2, "the error")
    words(c, 9.9, 6.2, "what holds")
    for x in (3.1, 9.9):
        c.circle((x, 3.35), 1.95, fill=tint(BRIGHT, 0.8 if x < 5 else 0.75), color=tint(BRIGHT, 0.3), width=1.4, layer=FILL)
    for x, y in ((2.2, 4.1), (3.6, 4.4), (4.1, 3.2), (2.9, 3.1), (1.9, 2.7), (3.2, 2.0)):
        c.circle((x, y), 0.42, fill=BRIGHT, color="#7F1D1D", width=1.0, layer=MARK)
        c.circle((x, y), 0.18, fill=tint(BRIGHT, 0.35), color=None, layer=MARK)
    cross(c, 3.1, 3.35, 2.2)
    words(c, 3.1, 0.8, "red blood cells")
    for x, y in ((9.0, 4.3), (10.4, 4.6), (11.2, 3.6), (9.8, 3.4), (8.6, 3.0), (10.6, 2.4), (9.4, 2.1)):
        c.circle((x, y), 0.2, fill="#0F6868", color=None, layer=MARK)
        c.circle((x + 0.12, y + 0.02), 0.2, fill="#0F6868", color=None, layer=MARK)
        c.segment((x - 0.06, y), (x + 0.18, y), color="#FCA5A5", width=2.6, layer=MARK)
    words(c, 9.9, 0.8, "water with single myoglobin")
