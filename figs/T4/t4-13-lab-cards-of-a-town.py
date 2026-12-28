"""T4, Chapter 13: three cards of the game"""

from _t4_13 import ENERGY, figure, FULL, GREY, MASS, page, words, works

H = 2.3


@figure("t4-13-lab-cards-of-a-town", size=(FULL, H), kind="drawing",
        alt="Three cards. The acid plant gives 6 steam and 4 warm water and takes nothing. The paper mill gives 2 warm water and takes 5 steam and 3 straw. The drinks works gives nothing and takes 1 steam and 1 carbon dioxide. Together they buy 3 straw and 1 carbon dioxide and throw 6 warm water away, which makes 10 points.")
def f(c):
    page(c, FULL, H)
    def card(x, name, gives, takes):
        c.rounded_rect(x - 1.7, 0.9, x + 1.7, 5.5, 0.2, color="ink", width=1.4, fill="#ffffff")
        words(c, x, 5.0, name)
        c.segment((x - 1.45, 4.6), (x + 1.45, 4.6), color="light", width=1.0)
        words(c, x - 1.4, 4.2, "gives", pos="right", colour=GREY)
        for k, t in enumerate(gives or ["nothing"]):
            words(c, x - 1.4, 3.7 - 0.45 * k, t, pos="right", colour=ENERGY if gives else GREY)
        words(c, x - 1.4, 2.5, "takes", pos="right", colour=GREY)
        for k, t in enumerate(takes or ["nothing"]):
            words(c, x - 1.4, 2.0 - 0.45 * k, t, pos="right", colour=MASS if takes else GREY)

    card(2.1, "acid plant", ["6 steam", "4 warm water"], [])
    card(6.7, "paper mill", ["2 warm water"], ["5 steam", "3 straw"])
    card(11.3, "drinks works", [], ["1 steam", "1 carbon dioxide"])
    words(c, 6.7, 0.4, "bought: 3 straw, 1 carbon dioxide.  thrown away: 6 warm water.  10 points", colour=GREY)
