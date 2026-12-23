"""P3, Chapter 13, fig:sqz-factory-cards. Ten cards of invented works."""

from _p3_13 import ROSE, SKY, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
CARDS = (("A", 300, 100), ("B", 350, 300), ("C", 400, 50), ("D", 400, 200), ("E", 450, 10), ("F", 450, 100), ("G", 450, 300), ("H", 500, 200), ("I", 550, 50), ("J", 550, 300))


@figure("p3-13-factory-cards", size=(FULL, 2.6), kind="drawing",
        alt="Ten cards with a letter, a temperature and a pressure. A: 300 degrees Celsius, 100 atmospheres. B: 350, 300. C: "
            "400, 50. D: 400, 200. E: 450, 10. F: 450, 100. G: 450, 300. H: 500, 200. I: 550, 50. J: 550, 300.")
def factory_cards(c):
    page(c, FULL, 2.6)
    for k, (name, t, p) in enumerate(CARDS):
        x, y = 0.3 + 2.6 * (k % 5), 3.45 - 3.1 * (k // 5)
        c.rounded_rect(x, y, x + 2.4, y + 2.8, 0.18, fill="#FBF7EC", color="#8A7B52", width=0.9)
        words(c, (x + 1.2, y + 2.2), name, size="Large")
        c.segment((x + 0.3, y + 1.7), (x + 2.1, y + 1.7), color="#8A7B52", width=0.6)
        words(c, (x + 1.2, y + 1.15), f"{t} °C", color=ROSE)
        words(c, (x + 1.2, y + 0.5), f"{p} atm", color=SKY)
