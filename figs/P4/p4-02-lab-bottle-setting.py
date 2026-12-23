"""P4, Chapter 2, fig:fad-lab-bottle-setting. The bottle in the basin, its marks that count from the hole, and the camera."""

from _p4_02 import FULL, GREY, WATER, bottle, page, tint

from chb.figlib import figure

S = 0.185                    # cm of the page for one cm of the lab


@figure("p4-02-lab-bottle-setting", size=(FULL, 2.55), kind="apparatus",
        alt="A plastic bottle without its cap stands at the left end of a wide basin. A hole sits 3 centimetres above its foot, and a jet flies to the right "
            "into the basin. A strip of tape beside the hole has marks from 0 at the height of the hole to 16. A phone on a dry support stands on the left "
            "of the basin, at the height of the mark 10.")
def setting(c):
    page(c, FULL, 2.55)
    x, y, w = 4.0, 0.75, 8.5 * S
    foot = y - 0.08
    # the basin, 45 cm long
    xb = x - 0.45
    c.path([(xb - 0.35, foot + 1.2), (xb - 0.1, foot), (xb + 45 * S * 0.98, foot), (xb + 45 * S * 0.98 + 0.25, foot + 1.2)], width=1.2)
    c.path([(xb - 0.1, foot + 0.02), (xb + 45 * S * 0.98, foot + 0.02), (xb + 45 * S * 0.98 + 0.03, foot + 0.16), (xb - 0.13, foot + 0.16)],
           closed=True, color=None, fill=tint(WATER, 0.72))
    hole = 3 * S
    bottle(c, x, y, w, 22 * S, hole + 13 * S, hole=hole, jet=13.5 * S)
    xs = x + w - 0.5
    c.path([(xs, y + 0.1), (xs + 0.26, y + 0.1), (xs + 0.26, y + hole + 17 * S), (xs, y + hole + 17 * S)], closed=True, color="muted", width=0.6, fill="#F6F1DF")
    for m in range(17):
        h = y + hole + m * S
        c.segment((xs, h), (xs + (0.26 if m % 4 == 0 else 0.14), h), color="ink", width=0.7)
        if m and m % 4 == 0:
            c.helper((xs + 0.26, h), (x + w + 0.45, h))
            c.text((x + w + 0.45, h), str(m), pos="right", gap=2, tick=True)
    c.text((x + w + 1.1, y + hole + 16 * S), "cm above the hole", pos="right", gap=4, color="muted")
    c.text((x + w + 0.55, y + hole + 0.26), "0, the hole", pos="right", gap=0, color="muted")
    # the phone and its support
    h = y + hole + 10 * S
    c.rounded_rect(1.15, h - 0.68, 1.4, h + 0.68, 0.05, color="ink", fill=tint(GREY, 0.6), width=0.9)
    c.path([(0.7, foot), (1.85, foot), (1.85, h - 0.72), (0.7, h - 0.72)], closed=True, color="muted", fill="#F2F3F5", width=0.8)
    c.helper((1.42, h), (xs, h))
    c.text((1.28, h + 1.0), "phone", pos="center")
    c.text((1.28, foot + 0.9), "dry", pos="center", color="muted")
