from _p8_03 import EDGE, GREY, METAL, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
ROWS = [(["each pair of a solid and a fluid", "has its own angle"], [r"the contact angle $\theta_\mathrm{c}$"]),
        (["three forces meet at the rim,", "and they balance"], [r"$\gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c}$"]),
        (["mercury meets glass at an angle", "of about 140°"], ["about 140°, still in our tables"])]


@figure("p8-03-history-young", size=(0.9 * FULL, 2.45), kind="story",
        alt="Three rows with an arrow in each. Left, in words of 1805: each pair of a solid and a fluid has its own angle; three forces meet "
            "at the rim and balance; mercury meets glass at about 140 degrees. Right, today: the contact angle theta c; the Young "
            "equation; about 140 degrees, still in our tables.")
def history(c):
    page(c, 0.9 * FULL, 2.45)
    c.text((2.95, 5.85), STRUT + "Young, 1805, in words", color=GREY)
    c.text((9.35, 5.85), STRUT + "today", color=GREY)
    for n, (old, new) in enumerate(ROWS):
        y = 4.75 - 1.8 * n
        c.rounded_rect(0.2, y - 0.7, 5.7, y + 0.7, 0.12, color=METAL, width=0.8, fill="white", layer=BACK)
        c.rounded_rect(6.8, y - 0.7, 11.9, y + 0.7, 0.12, color=EDGE, width=1.2, fill=tint(WATER, 0.9), layer=BACK)
        c.arrow((5.8, y), (6.7, y), width=1.2)
        for i, words in enumerate(old):
            c.text((2.95, y + 0.24 - 0.48 * i), STRUT + words)
        c.text((9.35, y), STRUT + new[0])
