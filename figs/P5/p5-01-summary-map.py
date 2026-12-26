"""P5, Chapter 1, fig:wlt-summary-map. One gap, four jobs, and the chapters that go on."""

from _p5_01 import FULL, GREY, JUMP, LOST, SHAKE, TURN, box, figure, link, page, say

H = 3.2
JOBS = (("it turns", "3.8", "Chapter 3", TURN), ("it shakes", "2143", "Chapters 4 to 7", SHAKE), ("electron lifted", "64,750", "Chapters 8, 9", JUMP), ("electron gone", "113,000", "Chapter 11", LOST))


@figure("p5-01-summary-map", size=(FULL, H), kind="map",
        alt="At the top a box: a gap in the light is a packet that fits between two states. Four arrows go to four boxes. It turns, 3.8 waves for each centimetre, Chapter 3. It shakes, 2143, Chapters 4 to 7. An electron is lifted, 64,750, Chapters 8 and 9. An electron is gone, 113,000, Chapter 11.")
def draw(c):
    page(c, FULL, H)
    top = box(c, 6.8, 6.9, 8.6, 1.4, ["one gap in the light", "= one packet that fits between two states"], colour=GREY, strong=True)
    for k, (words, packet, chapter, colour) in enumerate(JOBS):
        x = 1.7 + 3.4 * k
        b = box(c, x, 2.85, 3.15, 2.7, "", colour=colour)
        say(c, x, 3.7, words, pos="center", color=colour)
        say(c, x, 2.9, packet, pos="center", size="normalsize")
        say(c, x, 2.05, chapter, pos="center", color="mutedtext")
        link(c, top, b, colour=colour)
    say(c, 6.8, 0.75, r"packet of carbon monoxide in $\text{cm}^{-1}$, and the chapter that goes on", pos="center", color="mutedtext")
