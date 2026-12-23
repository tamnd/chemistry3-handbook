"""E1, Chapter 5, fig:tea-skin. The skin on green tea in three waters, photographs of Giacomin and co-authors 2023."""

from _e1_05 import page, say

from chb.figlib import FULL, figure, photo

SHOTS = (("green-tea-film-soft", "soft water"), ("green-tea-film-moderate", "harder water"), ("green-tea-film-hard", "hard water"))


@figure("e1-05-skin-breaks", size=(FULL, 1.35), kind="photograph",
        alt="Three square photographs of the broken skin on green tea. In soft water the plates are small, in harder water they are larger, and in hard water they are long.")
def plates(c):
    page(c, FULL, 1.35)
    for k, (name, words) in enumerate(SHOTS):
        photo.show(c, photo.read("photos/" + name), 1.95, (3.3 * k, 2.75), credit=False)
        say(c, 3.3 * k + 0.97, 3.1, words)
    for y, t in ((2.2, "Photographs:"), (1.8, "C. E. Giacomin"), (1.4, "and co-authors 2023,"), (1.0, "CC BY 3.0")):
        say(c, 9.4, y, t, "mutedtext", "right")
