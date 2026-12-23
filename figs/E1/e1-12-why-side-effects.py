"""E1, Chapter 12, fig:pil-side. One molecule and one kind of lock in three rooms: sore head, stomach, blood."""

from _e1 import page
from _e1_12 import ACTIVE, SKIN, STRUT, ellipse, tint
from _e1_ideas import box, link

from chb.figlib import FULL, figure

ROOMS = [("sore head", ["fewer messengers", "for pain"], "the headache fades", "wanted"),
         ("stomach", ["less protection", "against the acid"], "the stomach hurts", "not wanted"),
         ("blood", ["small plates", "stick less"], "clots form slowly", "wanted or not")]


@figure("e1-12-why-side-effects", size=(FULL, 2.45), kind="drawing",
        alt="A chart. One molecule in the blood goes to three rooms with the same lock. In the sore head fewer messengers for pain are made, and the headache fades: wanted. In the "
            "stomach there is less protection against the acid, and the stomach hurts: not wanted. In the blood the small plates stick less: wanted or not.")
def side(c):
    page(c, FULL, 2.45)
    c.view(0, 13.46, 0.65, 0.65 + 2.45 * 2.54)
    top = box(c, 6.73, 6.4, 4.6, 0.75, "the same molecule everywhere", ACTIVE, strong=True)
    for x, (name, what, effect, wanted) in zip((2.3, 6.73, 11.16), ROOMS, strict=True):
        b = box(c, x, 3.95, 4.0, 2.1, "", "#6B7280")
        link(c, top, (x, 4.05, 4.0, 2.1))
        c.text((x, 4.68), STRUT + name, pos="center", gap=0)
        c.path(ellipse((x - 1.45, 3.75), 0.32, 0.32, 60, 390), color="ink", width=2.2)          # the lock, with a piece in it
        c.circle((x - 1.2, 4.0), 0.12, color="ink", width=0.6, fill=ACTIVE)
        for k, t in enumerate(what):
            c.text((x - 0.95, 3.95 - 0.42 * k), STRUT + t, pos="right", gap=0)
        d = box(c, x, 1.85, 4.0, 0.7, effect, "#6B7280")
        link(c, b, d)
        c.text((x, 0.95), STRUT + wanted, pos="center", gap=0, color="#0F6868" if wanted == "wanted" else "#B3471B" if wanted == "not wanted" else "mutedtext")
    assert tint(SKIN, 0.4)
