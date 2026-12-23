"""S13, Chapter 12, fig:dec-problem-five-cases. Five people: which ones are irradiated, and which ones carry the source?"""

from _s13 import page
from _s13_12 import GAMMA, person, ray, tint

from chb.figlib import FULL, figure

SKIN = tint("#CA8A04", 0.85)


def dots(c, pts):
    for x, y in pts:
        c.circle((x, y), 0.06, color="ink", fill="#1F2937", width=0.3)


@figure("s13-12-problem-five-cases", size=(FULL, 2.4), kind="drawing",
        alt="Five people in a row, with numbers. 1: rays from a machine go through the chest. 2: black dust lies on the shoes. 3: black "
            "dots are spread in the body. 4: a watch lies in a closed glass case beside the person. 5: black dots are in the chest and "
            "in the air around the head.")
def five(c):
    page(c, FULL, 2.4)
    h, y = 4.0, 1.05
    xs = [1.75, 4.2, 6.6, 8.85, 12.0]
    spots = [person(c, x, y, h, fill=SKIN, inside=(12, 8) if k == 2 else None) or [] for k, x in enumerate(xs)]
    for k, x in enumerate(xs):
        c.text((x, 0.5), str(k + 1))
    # 1, a machine and its rays
    c.rounded_rect(0.1, 3.2, 0.6, 4.0, 0.06, color="ink", width=0.9, fill="#94A3B8")
    for v in (3.35, 3.85):
        ray(c, (0.65, v), (2.95, v), GAMMA, waves=8, amp=0.06)
    # 2, dust on the shoes
    dots(c, [(4.2 + u, 1.05 + v) for u, v in ((-0.4, 0.05), (-0.3, 0.14), (-0.18, 0.05), (0.18, 0.05), (0.3, 0.13), (0.4, 0.04), (0.55, 0.02), (-0.56, 0.02))])
    dots(c, spots[2])
    # 4, a watch in a glass case
    c.rounded_rect(9.95, 1.05, 10.95, 2.15, 0.05, color="muted", width=1.0, fill=tint("#0EA5E9", 0.88))
    c.circle((10.45, 1.55), 0.3, color="ink", width=0.9, fill="white")
    c.segment((10.45, 1.55), (10.45, 1.76), color="ink", width=0.8)
    c.segment((10.45, 1.55), (10.6, 1.5), color="ink", width=0.8)
    # 5, a gas in the air and in the chest
    dots(c, [(12.0 + u, 1.05 + v) for u, v in ((-0.35, 2.75), (-0.2, 2.45), (0.22, 2.7), (0.33, 2.4), (-0.3, 2.2), (0.12, 2.3),
                                              (-0.85, 3.6), (0.8, 3.85), (0.65, 3.2), (-0.6, 4.1), (0.95, 2.9), (-1.0, 2.9))])
