"""Q2, Chapter 6, fig:ens-check-gas. Check question: four bars, four gases."""

from _q2_06 import FLY, FULL, GREY, SHAKE, SMALL, TURN, figure, key, lifted, num, page, part, words

H = 2.7
BARS = {"argon": (num.flight(39.95), 0, 0), "carbon dioxide": (num.flight(43.99), num.turn((0.39021,), 2), 2 * num.shake(667) + num.shake(1333) + num.shake(2349)),
        "nitrogen": (num.flight(28.0061), num.turn((1.989582,), 2), 0), "water": (num.flight(18.0106), num.turn((27.877, 14.512, 9.285), 2), 0.03)}
ORDER = ("water", "argon", "carbon dioxide", "nitrogen")                 # A, B, C, D
assert abs(sum(BARS["argon"]) - 154.8) < 0.1 and abs(sum(BARS["carbon dioxide"]) - 213.8) < 0.1


@figure("q2-06-check-which-gas", size=(FULL, H), kind="graph",
        alt="Four bars without names. A has flight 144.9 and turning 43.8. B has flight 154.8 and nothing else. C has flight 156.0, turning 54.7 and a small part of shaking, 3.0. D has flight 150.4 and "
            "turning 41.2.")
def f(c):
    page(c, H)
    x0, k = 1.3, 10.6 / 220
    key(c, 2.2, 6.45, (("flight", FLY), ("turning", TURN), ("shaking", SHAKE)), step=3.4)
    for i, g in enumerate(ORDER):
        y, x = 5.35 - 1.05 * i, x0
        words(c, 0.7, y, "ABCD"[i])
        for v, color in zip(BARS[g], (FLY, TURN, SHAKE)):
            if v > 0.1:
                part(c, x, y - 0.32, x + k * v, y + 0.32, color)
                if v > 20:
                    lifted(c, x + k * v / 2, y, f"{v:.1f}", color=color)
                x += k * v
    c.segment((x0, 1.55), (x0, 5.85), width=0.9)
    c.segment((x0, 1.55), (12.9, 1.55), width=0.9)
    for v in (0, 50, 100, 150, 200):
        c.segment((x0 + k * v, 1.55), (x0 + k * v, 1.45), width=0.8)
        words(c, x0 + k * v, 1.15, str(v), size=SMALL)
    words(c, 7.1, 0.5, "entropy in J/(mol K) at 298.15 K and 1 bar", color=GREY)
