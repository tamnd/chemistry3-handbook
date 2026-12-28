"""Q2, Chapter 11, fig:chg-ears. Two levels, their mean with a coupling, and the measured lines."""

from _q2_11 import FULL, GREY, MEASURED, MINUS, PLUS, level, page, true_minus, words

from chb.figlib import figure


@figure("q2-11-rabbit-ears-or-two-kinds", size=(FULL, 2.7), kind="energy-profile",
        alt="Three columns of levels. Left two levels at minus 10.64 and minus 12.33 electronvolt. In the middle two equal levels at minus 11.49 with a double arrow between them, 0.85. "
            "Right the measured lines at 12.62 and 14.8 electronvolt.")
def fig(c):
    page(c, FULL, 2.7)
    up, down = level(5), level(4)
    mean, half = (up + down) / 2, (up - down) / 2
    assert [round(v, 2) for v in (up, down, mean, half)] == [-10.64, -12.33, -11.49, 0.85]
    y = lambda e: 5.6 + 1.0 * (e + 10.2)  # noqa: E731
    for e in (up, down):
        c.segment((0.9, y(e)), (3.3, y(e)), color=PLUS, width=2.2)
        words(c, 2.1, y(e) + 0.27, f"{true_minus(e)} eV")
    for x in (5.3, 6.95):
        c.segment((x, y(mean)), (x + 1.2, y(mean)), color=MINUS, width=2.2)
    words(c, 6.72, y(mean) + 0.85, f"both {true_minus(mean)} eV")
    c.arc((6.72, y(mean) - 0.05), 0.62, 200, 340, width=1.0)
    words(c, 6.72, y(mean) - 0.95, f"coupling {half:.2f} eV")
    for a, b in ((up, mean), (down, mean)):
        c.segment((3.45, y(a)), (5.15, y(b)), color=GREY, width=0.8, dash="dashed")
    for e in (12.62, 14.8):
        c.segment((9.9, y(-e)), (12.3, y(-e)), color=MEASURED, width=2.6)
        words(c, 11.1, y(-e) + 0.27, f"{e:g} eV")
    words(c, 2.1, 0.3, "levels")
    words(c, 6.72, 0.3, "after a turn by 45°")
    words(c, 11.1, 0.3, "measured lines")
