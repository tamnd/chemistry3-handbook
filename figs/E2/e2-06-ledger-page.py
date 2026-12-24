"""E2, Chapter 6: twelve sentences in three columns: measured, calculated, still argued about."""

from _e2_06 import COMPUTED, FINE, FULL, INK, STUFF, card, figure, page, tint, words

H = 3.5
COLUMNS = (("measured", INK, (("CO₂ has grown by half", "since 1750"), ("the CO₂ of the air has", "ever less carbon-13"), ("2025 was 1.4 °C warmer", "than 1850 to 1900"), ("CO₂ bites a hole in the", "light, seen from space"))),
           ("calculated", COMPUTED, (("a doubling pushes with", "3.7 to 4.0 W/m²"), ("people made 1.37 °C", "of the 1.39 °C of 2025"), ("without the gases the", "earth would have −18 °C"), ("a quarter of a pulse", "stays for 1000 years"))),
           ("still argued about", STUFF, (("where a doubling lies", "in 2.6 to 3.9 °C"), ("what the low clouds do", "when it gets warmer"), ("how much warming", "the haze has hidden"), ("how the rain changes", "in one region"))))


@figure("e2-06-ledger-page", size=(FULL, H), kind="drawing",
        alt="Three columns with four cards each. Measured: CO2 grew by half since 1750; the CO2 of the air has ever less carbon-13; the ground was 1.4 degrees warmer in 2025 than in 1850 to 1900; the bite of CO2 is seen from space. Calculated: a doubling pushes 3.7 to 4.0 watts; people made 1.37 of 1.39 degrees; without the gases minus 18 degrees; a quarter of a pulse stays 1000 years. Still argued about: where in 2.6 to 3.9 degrees; what low clouds do; how much the haze hides; how much rain falls in one region.")
def draw(c):
    page(c, FULL, H)
    for k, (name, color, cards) in enumerate(COLUMNS):
        x = 0.1 + 4.5 * k
        words(c, x + 2.12, 8.3, name, color)
        for n, (a, b) in enumerate(cards):
            y = 6.2 - 2.0 * n
            card(c, x, y, x + 4.25, y + 1.6, color=color, fill=tint(color, 0.93), width=1.2)
            words(c, x + 2.12, y + 1.07, a, size=FINE)
            words(c, x + 2.12, y + 0.53, b, size=FINE)
