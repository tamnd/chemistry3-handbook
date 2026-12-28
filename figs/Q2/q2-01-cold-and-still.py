"""Q2, Chapter 1, fig:pln-still. Many arrangements over each other, and one of them."""
from _q2_01 import ETHANOL, FULL, card, ethanol, figure, lines, middle, np, page


@figure("q2-01-cold-and-still", size=(FULL, 2.5), kind="particles",
        alt="Two panels. Left, about ten arrangements of one ethanol molecule drawn over each other, so that its atoms look like smeared clouds: the real molecule at room temperature. "
            "Right, one sharp drawing of the same molecule: the model.")
def still(c):
    page(c, FULL, 2.5)
    card(c, 0.15, 0.7, 6.55, 6.2)
    card(c, 6.95, 0.7, 13.3, 6.2)
    lines(c, 3.35, 0.35, "the gas at 25 °C, one molecule at ten times", color="muted")
    lines(c, 10.1, 0.35, "the model", color="muted")
    rng = np.random.default_rng(5)
    for i in range(10):
        xyz = ethanol(float(rng.choice([0, 120, -120])) + rng.normal(0, 14)) + rng.normal(0, 0.055, (9, 3))
        middle(c, ETHANOL, 12 + rng.normal(0, 7), 15 + rng.normal(0, 7), 0.95, np.array([3.35, 3.45]) + rng.normal(0, 0.07, 2), xyz, ghost=i < 9)
    middle(c, ETHANOL, 12, 15, 0.95, (10.1, 3.45), ethanol())
