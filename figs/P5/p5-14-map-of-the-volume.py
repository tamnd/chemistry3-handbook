"""P5, Chapter 14, fig:unk-map. Fourteen chapters and the question that each of them asks of one spectrum."""

from _p5 import JUMP, LOST, SHAKE, TURN
from _p5_14 import FULL, GREY, RIGHT, box, figure, link, page

H = 3.6


@figure("p5-14-map-of-the-volume", size=(FULL, H), kind="map",
        alt="In the middle a box with the words one spectrum. Around it eight boxes with the numbers of the chapters: 1 and 2 which job and who may, 3 teeth and size, 4 and 6 places and springs, 5 bands, holes and needles, 7 Raman light, 8, 9 and 11 electrons, 10 width, 12 the machine, 13 air and stars. Below stands 14, a name with two witnesses.")
def draw(c):
    page(c, FULL, H)
    m = box(c, 6.7, 5.1, 3.2, 1.0, "one spectrum", GREY, strong=True)
    around = ((2.0, 8.0, ["1, 2: which job,", "and who may?"], GREY), (6.7, 8.0, ["12: is the machine", "honest?"], GREY), (11.4, 8.0, ["3: teeth, so how", "large?"], TURN),
              (2.0, 5.1, ["13: from where does", "the light come?"], RIGHT), (11.4, 5.1, ["5: hole, needle,", "missing teeth"], SHAKE),
              (2.0, 2.2, ["10: how wide,", "and why?"], GREY), (6.7, 2.2, ["7: what does Raman", "light add?"], SHAKE), (11.4, 2.2, ["4, 6: which place,", "which spring?"], SHAKE))
    for x, y, words, colour in around:
        b = box(c, x, y, 3.6, 1.2, words, colour)
        link(c, b, m)
    a = box(c, 3.6, 0.65, 6.6, 0.8, "8, 9, 11: electrons that go up or leave", JUMP)
    z = box(c, 10.6, 0.65, 5.2, 0.8, "14: a name, with two witnesses", RIGHT, strong=True)
    assert a and z and LOST
