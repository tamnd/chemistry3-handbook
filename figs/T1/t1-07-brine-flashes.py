"""T1, Chapter 7, Section 5. Sea water boils in three tanks with falling pressure."""

from _t1 import MASS, arrow, page, words
from _t1_07 import GREY, tank

from chb.figlib import FULL, figure

H = 2.85
T = (90, 70, 50, 30)
KPA = (31.2, 12.4, 4.25)
LEFT = (1000, 964.0, 930.1, 898.2)                 # kg of brine, from the balances of energy in the text
SALT = tuple(35000 / m for m in LEFT)
STEAM = tuple(a - b for a, b in zip(LEFT, LEFT[1:]))
assert [round(s, 1) for s in SALT] == [35.0, 36.3, 37.6, 39.0]
assert [round(s) for s in STEAM] == [36, 34, 32] and round(sum(STEAM)) == 102


@figure("t1-07-brine-flashes", size=(FULL, H), kind="drawing",
        alt="Three tanks in a row. 1000 kg of sea water of 90 degrees Celsius with 35 g of salt in each kilogram comes in from the left. Tank 1 has 31.2 kPa and 70 degrees, tank 2 has 12.4 kPa and 50 degrees, tank 3 has 4.25 kPa and 30 degrees. Steam leaves at the top of each one: 36, 34 and 32 kg. The brine goes from tank to tank: 964 kg with 36.3 g/kg, 930 kg with 37.6, and at the end 898 kg with 39.0.")
def way(c):
    page(c, FULL, H)
    y = 1.9
    for k in range(3):
        x = 2.55 + 3.65 * k
        tank(c, x, 1.55, x + 1.75, 5.35, 0.4 - 0.03 * k, r=0.35)
        words(c, x + 0.875, 4.3, [f"{KPA[k]:g} kPa", f"{T[k + 1]} °C"])
        arrow(c, [(x + 0.875, 5.35), (x + 0.875, 6.3)], kind="gone")
        words(c, x + 0.875, 6.75, f"{STEAM[k]:.0f} kg of steam", colour=GREY)
        arrow(c, [(x + 1.75, y), (x + 3.6, y)], colour=MASS, width=1.6)
        words(c, x + 1.75 + 0.95, y + 0.45, f"{LEFT[k + 1]:.0f} kg", pos="center")
        words(c, x + 1.75 + 0.95, y - 0.5, f"{SALT[k + 1]:.1f} g/kg", colour=MASS)
    arrow(c, [(0.2, y), (2.5, y)], colour=MASS, width=1.6)
    words(c, 1.3, y + 0.85, ["1000 kg", "90 °C"])
    words(c, 1.3, y - 0.5, "35 g/kg", colour=MASS)
