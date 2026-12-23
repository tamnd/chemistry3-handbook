"""Two series of energies that come down to a right value: sums of bells for hydrogen, and sines for a box with a step.

Nothing is downloaded. `--make` computes both tables with numpy and scipy. `--check` looks at the tables only, and it solves the box
with the step a second time from its two sines."""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = 2.0                                # height of the right half, in units of the lowest level of the flat box


def bells(logs):
    """The best mixture of normalized bells exp(-g r^2) at a proton, lengths in bohr, energy in hartree."""
    import numpy as np
    from scipy.linalg import eigh
    g = np.exp(np.asarray(logs))
    total, product = np.add.outer(g, g), np.multiply.outer(g, g)
    overlap = (2 * np.sqrt(product) / total) ** 1.5
    energy = overlap * (3 * product / total - 2 * np.sqrt(total / math.pi))
    level, mixture = eigh(energy, overlap)
    c = mixture[:, 0] * np.sign(mixture[0, 0])
    tip = float((c * (2 * g / math.pi) ** 0.75).sum()) ** 2 * math.pi
    return float(level[0]), g, c, tip


def sines(n):
    """The energies of the box with the step from its first n sines."""
    import numpy as np
    h = np.zeros((n, n))
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            if a == b:
                h[a - 1, a - 1] = a * a + STEP / 2
            elif (a + b) % 2:
                h[a - 1, b - 1] = STEP / math.pi * (math.sin((a + b) * math.pi / 2) / (a + b) - math.sin((a - b) * math.pi / 2) / (a - b))
    return np.linalg.eigvalsh(h)


def right_value(low=1.0, high=1.99):
    """The lowest level of the box with the step: a sine on the left and a curve on the right that meet with one slope."""
    def gap(e):
        left, right = math.pi * math.sqrt(e), math.pi * math.sqrt(STEP - e)      # below the step: a sum of two exponentials
        return left / math.tan(left / 2) + right / math.tanh(right / 2)
    for _ in range(100):
        middle = (low + high) / 2
        low, high = (middle, high) if gap(low) * gap(middle) > 0 else (low, middle)
    return low


def make():
    from scipy.optimize import minimize
    import numpy as np
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "bells.csv"), "w") as f:
        f.write("bells,energy_hartree,error_hartree,density_at_nucleus,exponents,coefficients\n")
        start = np.array([math.log(0.28)])
        for n in range(1, 7):
            best = minimize(lambda x: bells(x)[0], start, method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-14, "maxiter": 40000, "maxfev": 40000})
            best = minimize(lambda x: bells(x)[0], best.x, method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-14, "maxiter": 40000, "maxfev": 40000})
            e, g, c, tip = bells(np.sort(best.x))
            f.write(f"{n},{e:.6f},{e + 0.5:.6f},{tip:.4f},{' '.join(f'{v:.5f}' for v in g)},{' '.join(f'{v:.4f}' for v in c)}\n")
            start = np.append(np.sort(best.x) - 0.3, np.max(best.x) + 1.2)
    with open(os.path.join(HERE, "extract", "sines.csv"), "w") as f:
        f.write("sines,energy,error,second_energy\n")
        right = right_value()
        for n in range(1, 15):
            e = sines(n)
            f.write(f"{n},{e[0]:.6f},{e[0] - right:.6f},{f'{e[1]:.6f}' if n > 1 else ''}\n")
    check()


def check():
    def rows(name):
        with open(os.path.join(HERE, "extract", name), newline="") as f:
            return list(csv.DictReader(f))
    b, s, right = rows("bells.csv"), rows("sines.csv"), right_value()
    assert abs(right - 1.765821) < 1e-6, "the right value of the box is another one"
    for table, key, line in ((b, "energy_hartree", -0.5), (s, "energy", right)):
        e = [float(r[key]) for r in table]
        assert all(x >= line for x in e), "an energy lies below the right value"
        assert all(x >= y for x, y in zip(e, e[1:])), "an energy goes up"
    assert abs(float(b[0]["energy_hartree"]) + 4 / (3 * math.pi)) < 1e-6, "one bell has another energy"
    print("the tables are right")


if __name__ == "__main__":
    {"--make": make, "--check": check}[sys.argv[1]]()
