"""F6, front matter, fig:f6-long-strip-3. From 1600 to 1800, with the words and the dates of the chapters."""

from _f6_00 import FULL, H, draw, figure

EUROPE = [
    (1630, "1630", "Jean Rey: tin gains weight, and it comes from the air", 4),
    (1661, "1661", "Robert Boyle, The Sceptical Chymist", 3),
    (1662, "1662", "van Helmont's willow in English", 3),
    (1673, "1673", "Boyle weighs metals from the fire", 4),
    (1756, "1756", "Lomonosov weighs a closed vessel", 4),
    (1774, "1774", "Priestley gets a gas from red powder", 5),
    (1777, "1777", "Scheele prints his book on air and fire", 5),
    (1789, "1789", "Lavoisier's Traité, with the plates of Marie-Anne Paulze Lavoisier", 5),
    (1791, "1791", "Kirwan gives up phlogiston", 4),
    (1794, "1794", "Mrs Fulhame prints her Essay; Lavoisier is executed", "4, 5"),
]
OTHERS = [
    (1679, "1679", "Tavernier writes of steel from Golconda that goes to Persia", 1),
    (1750, "18th century", "dyers in India paint and dye the chintz of our picture. Nobody wrote down who", 10),
    (1798, "1798", "T. P. Smith praises Mrs Fulhame before the chemists of Philadelphia", 4),
]


@figure("f6-00-long-strip-3", size=(FULL, H), aspect="auto", kind="story",
        alt=("A time line that runs down, from 1600 to 1800, with Europe on the left and other places on the right. Left: 1630, 1661, "
             "1662, 1673, 1756, 1774, 1777, 1789, 1791, 1794. Right: 1679, 18th century, 1798."))
def strip(c):
    draw(c, 1600, 1800, (1600, 1625, 1650, 1675, 1700, 1725, 1750, 1775, 1800), EUROPE, OTHERS)
