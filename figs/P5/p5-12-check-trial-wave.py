"""P5, Chapter 12, fig:ftr-check-trial. A signal and one trial wave, with room for the products."""

from _p5_10 import FULL, INK, W, figure, page, rect, says, table, tint

H = 1.5
SIGNAL, TRIAL = [2, 0, -2, 0] * 3, [1, 0.5, -0.5, -1, -0.5, 0.5] * 2


def word(v):
    return f"{v:g}".replace("-", "−")


@figure("p5-12-check-trial-wave", size=(FULL, H), kind="drawing",
        alt="A table with twelve columns for the places 0 to 11 micrometres. The signal is 2, 0, minus 2, 0, and so on three times. The trial wave is 1, 0.5, minus 0.5, minus 1, minus 0.5, 0.5, and the same again. The row for the products is empty.")
def draw(c):
    page(c, FULL, H)
    assert sum(a * b for a, b in zip(SIGNAL, TRIAL, strict=True)) == 0
    widths = (2.3,) + (0.88,) * 12
    top = H * 2.54 - 0.2
    rect(c, 0.3 + 2.3, top - 2.8, 0.3 + 2.3 + 12 * 0.88, top - 2.1, None, tint(INK, 0.93), 0)
    table(c, 0.3, top, widths, [["$\\delta$, µm", *[str(k) for k in range(12)]], ["signal", *map(word, SIGNAL)], ["trial wave", *map(word, TRIAL)], ["product", *[""] * 12]],
          h=0.7, align="l" + "c" * 12)
    says(c, W - 0.3, 0.35, "calculated")
