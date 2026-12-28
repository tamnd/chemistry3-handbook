"""The numbers that chapters of E3 share (docs/plan/volumes/E3.md, Section 3.2), and the formulas behind them.

`python3 figs/E3/_e3_numbers.py` works the tables out again and compares them with the plan.
"""

import math

GAS = 8.314462618                        # J/(mol K)

# Table A, the lowest water activity for growth. The chapter that prints a value names its source.
GROWTH = {"Clostridium botulinum E": 0.97, "Escherichia coli": 0.95, "Clostridium botulinum A and B": 0.94, "Bacillus cereus": 0.93,
          "Listeria": 0.92, "Bacillus subtilis": 0.91, "Staphylococcus aureus": 0.86, "most moulds": 0.80}

# Table D, decimal reduction times in curd in minutes: (temperature in °C, Salmonella, Listeria).
CURD = ((48, 91.74, 96.15), (54, 16.05, 23.42), (60, 4.50, 6.08), (65, 1.62, 2.32), (70, 0.80, 0.90))

# Table F, melting points of the six forms of cocoa butter in °C.
COCOA = {"I": 17.3, "II": 23.3, "III": 25.5, "IV": 27.5, "V": 33.8, "VI": 36.3}


def factor(energy, low, high):
    """The factor by which a rate grows from low to high (°C) for an activation energy in kJ/mol. Table C."""
    a, b = low + 273.15, high + 273.15
    return math.exp(1000 * energy / GAS * (1 / a - 1 / b))


def norrish(water, k=6.777):
    """Water activity of a syrup from the mole fraction of water, with the constant of Norrish for sucrose (Zuorro 2021)."""
    return water * math.exp(-k * (1 - water) ** 2)


def gab(a, first=7.0, c=15.0, k=0.75):
    """Water in g per 100 g of dry matter at the water activity a, by the equation of Guggenheim, Anderson and de Boer."""
    return first * c * k * a / ((1 - k * a) * (1 - k * a + c * k * a))


def equal_time(time, low, high, z):
    """The time at high (°C) with the same effect as time at low."""
    return time * 10 ** ((low - high) / z)


def z_from(points):
    """z from a straight line through the logarithm of D against the temperature: points = ((°C, D), ...)."""
    n = len(points)
    x, y = [p[0] for p in points], [math.log10(p[1]) for p in points]
    mx, my = sum(x) / n, sum(y) / n
    return -sum((a - mx) ** 2 for a in x) / sum((a - mx) * (b - my) for a, b in zip(x, y, strict=True))


if __name__ == "__main__":
    plan = {30: (1.59, 1.50, 1.37, 1.22, 2.0), 50: (2.18, 1.97, 1.69, 1.39, 3.3), 60: (2.54, 2.25, 1.88, 1.48, 4.1),
            80: (3.47, 2.95, 2.32, 1.69, 6.7), 100: (4.74, 3.87, 2.86, 1.93, 10.7)}
    for energy, row in plan.items():
        got = [factor(energy, a, b) for a, b in ((0, 10), (20, 30), (60, 70), (150, 160), (4, 20))]
        assert all(abs(g - r) < (0.006 if r < 5 and k < 4 else 0.06) for k, (g, r) in enumerate(zip(got, row, strict=True))), (energy, got)
    sugar, water = 65 / 342.30, 35 / 18.015
    x = water / (water + sugar)
    assert abs(x - 0.911) < 0.0006 and abs(norrish(x) - 0.863) < 0.0006, (x, norrish(x))
    assert [round(gab(a), 1) for a in (0.1, 0.2, 0.4, 0.6, 0.8, 0.9)] == [4.2, 6.0, 8.7, 11.8, 16.8, 20.9]
    assert round(60 * equal_time(30, 63, 72, 7)) == 93
    assert round(z_from([(t, s) for t, s, _ in CURD]), 1) == 10.7 and round(z_from([(t, m) for t, _, m in CURD]), 1) == 10.8
    print("the tables of the plan come out again")
