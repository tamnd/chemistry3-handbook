"""T6, Chapter 13, section 4. Three tanks to judge."""

from _t6 import page, says, scatter, words
from _t6_13 import cell
from _vessels import tank

from chb.figlib import FULL, figure

H = 2.4


@figure("t6-13-check-stay-or-go", size=(FULL, H), kind="drawing",
        alt="Three equal tanks with cells. Tank 1: ceiling of growth 0.40 per hour, flow 0.30, feed 10 grams per litre. Tank 2: ceiling 0.25, flow 0.30, feed 10. Tank 3: ceiling 0.40, flow 0.30, feed 0.20. In all three the food at half of the ceiling is 0.10 grams per litre.")
def draw(c):
    page(c, FULL, H)
    for k, (top, feed) in enumerate(((0.40, "10"), (0.25, "10"), (0.40, "0.20"))):
        x = 2.25 + 4.45 * k
        t = tank(c, x, 3.15, w=2.3, h=1.95, level=0.75, left=0.0, reach=0.55, feed=0.0)
        for p, q in scatter(9, x - 1.05, 3.3, x + 1.05, 4.55, r=0.17, seed=3 + k):
            if abs(p - x - 0.12) > 0.12:
                cell(c, p, q, 0.12, turn=p * 4)
        words(c, x, 2.75, f"tank {k + 1}")
        words(c, x, 1.5, [r"ceiling $\mu_\mathrm{max}$: " + f"{top:.2f} 1/h", "flow: 0.30 1/h", f"feed: {feed} g/L", r"half at $K_\mathrm{S}$: 0.10 g/L"], line=0.47)
    says(c, 13.35, 0.2, "invented, not to scale")
