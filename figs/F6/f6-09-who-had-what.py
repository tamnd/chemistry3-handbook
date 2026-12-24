"""F6, Chapter 9, fig:crd-who. Five people and five questions. A full square is in print, half a square is in print in part, an empty one is not found."""

from _f6_09 import FULL, GREY, SOFT, SOURCE, W, figure, page, say, tint

HEAD = (("order by", "weight"), ("empty", "places"), ("a number", "for a gap"), ("weights", "doubted"), ("behaviour", "foretold"))
PEOPLE = (("Béguyer de Chancourtois", "1862", (2, 0, 0, 0, 0)), ("John Newlands", "1864 to 1866", (2, 1, 2, 0, 0)), ("William Odling", "1864, 1865", (2, 2, 1, 0, 0)),
          ("Lothar Meyer", "1864, 1870", (2, 2, 1, 1, 0)), ("Dmitri Mendeleev", "1869, 1871", (2, 2, 2, 2, 2)))


@figure("f6-09-who-had-what", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="A table with five people and five questions. Order by weight: all five. Empty places: Newlands in part, because he took his back; Odling, Meyer and Mendeleev in full. A number for a gap: Newlands and Mendeleev in full, "
            "Odling and Meyer in part. Weights doubted: Meyer in part, Mendeleev in full. Behaviour foretold: only Mendeleev.")
def who(c):
    page(c, FULL, 2.45)
    x = lambda k: 5.55 + 1.72 * k
    for k, words in enumerate(HEAD):
        say(c, x(k), 5.8, list(words))
    for i, (name, years, has) in enumerate(PEOPLE):
        y = 4.55 - 0.98 * i
        c.segment((0.05, y + 0.49), (W - 0.05, y + 0.49), color=SOFT, width=0.7)
        say(c, 0.1, y + 0.2, name, pos="right", size="small")
        say(c, 0.1, y - 0.2, years, pos="right", color=GREY)
        for k, v in enumerate(has):
            s = 0.24
            corners = [(x(k) - s, y - s), (x(k) + s, y - s), (x(k) + s, y + s), (x(k) - s, y + s)]
            c.polygon(corners, color=SOURCE if v else GREY, fill=SOURCE if v == 2 else "white", width=1.1)
            if v == 1:
                c.polygon([corners[0], corners[1], corners[3]], color=None, fill=tint(SOURCE, 0.15))
                c.path(corners, closed=True, color=SOURCE, width=1.1)
