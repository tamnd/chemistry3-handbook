"""F5, Chapter 10: five cells after ten minutes. On the site the reader goes through the hour."""

from _f5_10 import CHOSEN, FINE, MINUTE, STRUT, Dice, copy, lives, page

from chb.figlib import FULL, figure


@figure("f5-10-thirty-dots", size=(FULL, 2.0), kind="particles",
        alt="Five boxes with thirty dots each, for five cells after ten minutes. Filled dots are copies that are left, and open rings are copies that "
            "have gone. The counts under the boxes are 14, 14, 17, 13 and 11.")
def dots(c):
    page(c, FULL, 2.0)
    counts = []
    for i, seed in enumerate(range(10, 15)):
        x0 = 0.15 + 2.66 * i
        c.rounded_rect(x0, 1.35, x0 + 2.5, 4.3, 0.3, color="muted", width=0.8, fill="#F6F9FC")
        left = [e is None or e > 10 for e in lives(30, MINUTE, 60, Dice(seed))]
        counts.append(sum(left))
        for j, here in enumerate(left):
            copy(c, x0 + 0.3 + 0.38 * (j % 6), 3.93 - 0.55 * (j // 6), here, r=0.135)
        c.text((x0 + 1.25, 4.65), STRUT + f"cell {i + 1}", size=FINE)
        c.text((x0 + 1.25, 0.95), STRUT + rf"\textbf{{{counts[-1]}}} left", color=CHOSEN)
    assert counts == [14, 14, 17, 13, 11]
    c.text((6.73, 0.35), STRUT + "after 10 minutes, one half-life", size=FINE)
