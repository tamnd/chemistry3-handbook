"""T1, Chapter 2, Section 5. Bread becomes rusk: the dry bread goes straight through."""

from _t1 import FILL, WATER, page, tint, words
from _t1_02 import DRY

from chb.figlib import FULL, figure

H = 2.6
SOLID, WET0, WET1 = 62.0, 0.38, 0.05
RUSK = SOLID / (1 - WET1)
OFF = 100 - RUSK
assert (f"{RUSK:.1f}", f"{OFF:.1f}") == ("65.3", "34.7")
K = 0.036                                 # cm for each kg


@figure("t1-02-substance-that-stays", size=(FULL, H), kind="drawing",
        alt="A band of dry bread, 62 kilograms, runs with the same width from left to right through a drying box. On the left a band of 38 kilograms of water lies on it, together 100 kilograms of bread. In the box a band of 34.7 kilograms of water turns up and leaves. On the right a thin band of 3.3 kilograms of water is left, together 65.3 kilograms of rusk.")
def way(c):
    page(c, FULL, H)
    y, s, w0, w1 = 1.05, SOLID * K, 38 * K, (RUSK - SOLID) * K
    x0, x1, xa = 2.6, 10.7, 6.1
    c.path([(x0, y), (x1, y), (x1, y + s), (x0, y + s)], closed=True, color=DRY, width=0.9, fill=tint(DRY, 0.6), layer=FILL)
    c.path([(x0, y + s), (x1, y + s), (x1, y + s + w1), (x0, y + s + w1)], closed=True, color=None, fill=tint(WATER, 0.6), layer=FILL)
    c.path([(x0, y + s + w1), (xa + w0 - w1, y + s + w1), (xa + w0 - w1, 5.75), (xa, 5.75), (xa, y + s + w0), (x0, y + s + w0)], closed=True, color=None,
           fill=tint(WATER, 0.6), layer=FILL)
    c.path([(x0, y + s + w0), (xa, y + s + w0), (xa, 5.75)], color=WATER, width=1.0)
    c.path([(xa + w0 - w1, 5.75), (xa + w0 - w1, y + s + w1), (x1, y + s + w1)], color=WATER, width=1.0)
    c.arrow((xa + (w0 - w1) / 2, 4.9), (xa + (w0 - w1) / 2, 6.35), color=WATER, width=1.6)
    words(c, xa + w0 - w1 + 0.1, 5.45, "34.7 kg of water off", pos="right", colour=WATER)
    c.rounded_rect(4.9, 0.65, 8.9, y + s + w0 + 0.25, 0.2, width=1.2)
    words(c, 6.9, 0.32, "the oven that dries")
    c.arrow((9.1, y + s / 2), (10.5, y + s / 2), width=1.4)
    c.arrow((2.8, y + s / 2), (4.2, y + s / 2), width=1.4)
    words(c, 6.9, y + s / 2, ["straight through:", "62 kg of dry bread"])
    words(c, 1.3, y + s + w0 / 2, ["water", "38 kg"])
    words(c, 1.3, y + s / 2, ["dry", "62 kg", "62 percent"])
    words(c, 12.0, y + s + w1 + 0.42, ["water 3.3 kg"])
    words(c, 12.0, y + s / 2, ["dry", "62 kg", "95 percent"])
    words(c, 1.6, 6.2, "bread: 100 kg")
    words(c, 11.9, 6.2, "rusk: 65.3 kg")
