"""P5, Chapter 1, fig:wlt-lab-cards-on-the-stick. Fourteen energies in the units of their trades."""

from _p5_01 import EV, FULL, GREY, LOSE_CO, box, figure, page, say, units

H = 3.6
CARDS = (("two states of ammonia", "24.0 GHz", 0.80), ("first turning step of CO", "115.3 GHz", 3.85), ("heat at 10 K", "0.862 meV", 6.95), ("heat of a room, 298 K", "2.48 kJ/mol", 207),
         ("bend of CO₂", "15.0 µm", 667), ("heat of a flame, 2000 K", "16.6 kJ/mol", 1390), ("shake of CO", "64.25 THz", 2143), ("O-H stretch of water", "2.734 µm", 3658),
         ("bond of iodine", "151 kJ/mol", 12623), ("red light", "700 nm", 14286), ("green light", "550 nm", 18182), ("ultraviolet light", "300 nm", 33333),
         ("lifted electron of CO", "8.03 eV", 64766), ("lost electron of CO", "14.01 eV", 112998))
WAYS = {"GHz": lambda v: v / 29.9792458, "meV": lambda v: v * EV / 1000, "µm": lambda v: 1e4 / v, "THz": lambda v: 1000 * v / 29.9792458,
        "nm": lambda v: 1e7 / v, "eV": lambda v: v * EV, "kJ/mol": lambda v: v / units(1)[3]}
ORDER = (6, 10, 3, 0, 12, 7, 9, 1, 13, 5, 8, 2, 11, 4)              # not sorted: the reader sorts them


@figure("p5-01-lab-cards-on-the-stick", size=(FULL, H), kind="drawing",
        alt="Fourteen cards in no order, each with a name and an energy: " + ". ".join(f"{name}, {number}" for name, number, _ in (CARDS[k] for k in ORDER)).replace("µm", "micrometres").replace("kJ/mol", "kilojoules for a mole") + ".")
def draw(c):
    page(c, FULL, H)
    assert sorted(ORDER) == list(range(14)) and abs(LOSE_CO - 14.014) < 1e-3
    for _, number, place in CARDS:
        value, unit = number.split()
        assert abs(WAYS[unit](float(value)) / place - 1) < 0.006, (number, place)
    for i, k in enumerate(ORDER):
        name, number, _ = CARDS[k]
        x, y = 2.35 + 4.45 * (i % 3), 8.3 - 1.8 * (i // 3)
        if i >= 12:
            x += 2.22
        box(c, x, y, 4.2, 1.55, "", colour=GREY)
        say(c, x, y + 0.32, number, pos="center", size="normalsize")
        say(c, x, y - 0.32, name, pos="center", color="mutedtext")
