"""E2, Chapter 7: one hundred molecules of carbon dioxide in clean rain, and the fifteen that have become ions."""

from _e2_07 import BACK, FULL, STUFF, figure, gas, np, page, tint, words

H = 2.35


@figure("e2-07-one-in-how-many", size=(FULL, H), kind="particles",
        alt="Five rows with twenty places. In 85 places there is a molecule of carbon dioxide. In the last 15 places, on a pale red ground, there are a hydrogencarbonate ion and a small ball for the hydrogen ion.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(10.03, 0.72, 13.2, 5.55, 0.15, color=None, fill=tint(STUFF, 0.88), layer=BACK)
    turn = np.random.default_rng(5).uniform(35, 145, 100)
    for k in range(100):
        x, y = 0.5 + 0.56 * (k // 5), 5.05 - 0.97 * (k % 5)
        if k < 85:
            gas(c, x, y, r=0.105, turn=float(turn[k]))
    x = np.linspace(10.6, 12.65, 3)
    for k in range(15):
        a, b = x[k % 3], 5.05 - 0.97 * (k // 3)
        gas(c, a - 0.05, b, "HCO3-", r=0.125)
        c.circle((a + 0.45, b + 0.2), 0.085, color=STUFF, fill="white", width=1.1)
    words(c, 5.0, 0.3, "85 stay CO₂")
    words(c, 11.6, 0.3, "15 are HCO₃⁻ and H⁺", STUFF)
