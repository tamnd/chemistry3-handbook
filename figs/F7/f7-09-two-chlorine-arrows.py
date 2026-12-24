"""F7, Chapter 9, fig:see-two-arrows. The two patterns of two bonds M-Cl, in trans and in cis, and the sum of the two changes."""

import math

from _f7 import page
from _f7_09 import INFRARED, SHAKE, pull

from chb.figlib import FULL, figure

FORMS = {"trans": ((1, 0), (-1, 0)), "cis": ((math.sqrt(0.5), math.sqrt(0.5)), (-math.sqrt(0.5), math.sqrt(0.5)))}


@figure("f7-09-two-chlorine-arrows", size=(FULL, 3.0), kind="drawing",
        alt="Four pictures of a metal atom M with two atoms A. In trans the two bonds lie on one line. When both get longer the two arrows are opposite and the sum is zero. When one gets longer and the other one shorter the arrows add. In cis the bonds make a right angle. The sum of the two arrows is not zero in both patterns: once it points up, once to the side.")
def four(c):
    page(c, FULL, 3.1)
    c.text((5.1, 7.5), "both longer")
    c.text((10.5, 7.5), "one longer, one shorter")
    zeros = 0
    for k, (form, bonds) in enumerate(FORMS.items()):
        for j, signs in enumerate(((1, 1), (1, -1))):
            x, y = 5.1 + 5.4 * j - 0.6, 5.65 - 3.35 * k - (0.45 if k else 0)
            if not j:
                c.text((0.3, 5.65 - 3.35 * k), form, pos="right", gap=0)
            for (a, b), s in zip(bonds, signs, strict=True):
                p = (x + 1.25 * a, y + 1.25 * b)
                c.segment((x, y), p, width=1.3)
                out = 0.36 if s > 0 else 1.0
                c.arrow((p[0] + out * a, p[1] + out * b), (p[0] + (out + 0.64 * s) * a, p[1] + (out + 0.64 * s) * b), color=SHAKE, width=1.8)
                c.circle(p, 0.27, color="ink", fill="#BBF7D0", width=1.0)
                c.text(p, "A", size="small")
            c.circle((x, y), 0.33, color="ink", fill="#E2E8F0", width=1.0)
            c.text((x, y), "M", size="small")
            total = [sum(s * b[i] for b, s in zip(bonds, signs, strict=True)) for i in (0, 1)]
            long = math.hypot(*total)
            zeros += long < 1e-9
            pull(c, (x, y - (0.95 if j or not k else 1.0)), total if long > 1e-9 else (1, 0), 0.55 * long, color=INFRARED)
            c.text((x, y - 1.65), "sum 0: dark" if long < 1e-9 else "a band", size="small", color=INFRARED if long > 1e-9 else "mutedtext")
    assert zeros == 1
