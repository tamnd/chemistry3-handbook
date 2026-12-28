"""T4, Chapter 5: the right kind, amount, time and place"""

from _t4_05 import BROWN, figure, FULL, GREY, harvest, LEAF, NITROGEN, page, panel, PHOSPHORUS, SOIL, tint, wheat, words

H = 2.15


@figure("t4-05-four-right-things", size=(FULL, H), kind="drawing",
        alt="Four panels. Kind: ammonium stays, nitrate runs. Amount: stop at the bend of the curve. Time: three small gifts while the wheat grows. Place: in the ground near the root.")
def f(c):
    page(c, FULL, H)
    for k, (head, ink) in enumerate((("kind", NITROGEN), ("amount", LEAF), ("time", PHOSPHORUS), ("place", SOIL))):
        x = 0.3 + 3.35 * k
        panel(c, x, 0.9, x + 3.05, 5.2, ink)
        words(c, x + 1.52, 4.8, head, colour=ink)
    for x, name, ink in ((1.15, r"$\mathrm{NH_4^+}$", NITROGEN), (2.5, r"$\mathrm{NO_3^-}$", BROWN)):
        c.circle((x, 3.3), 0.42, color=ink, width=1.1, fill=tint(ink, 0.75))
        words(c, x, 3.3, name)
    words(c, 1.15, 2.4, "stays")
    words(c, 2.5, 2.4, "runs")
    x0, y0 = 4.0, 1.95
    c.segment((x0, y0), (x0 + 2.4, y0), color=GREY, width=1.0)
    c.segment((x0, y0), (x0, y0 + 2.4), color=GREY, width=1.0)
    c.path([(x0 + 2.3 * t / 300, y0 + 2.1 * harvest(t) / 110) for t in range(0, 301, 10)], color=LEAF, width=2.0)
    words(c, x0 + 1.2, 1.5, "stop at the bend")
    for i, h in enumerate((0.4, 0.8, 1.2)):
        x = 7.6 + 0.85 * i
        wheat(c, x, 2.1, h)
        c.circle((x + 0.25, 2.0), 0.1, color=PHOSPHORUS, width=0.8, fill=tint(PHOSPHORUS, 0.4))
    c.segment((7.2, 1.9), (9.85, 1.9), color=SOIL, width=1.2)
    words(c, 8.5, 1.5, "three small gifts")
    c.polygon([(10.5, 1.95), (13.25, 1.95), (13.25, 3.0), (10.5, 3.0)], fill=tint(SOIL, 0.75), color=None)
    c.segment((10.5, 3.0), (13.25, 3.0), color=SOIL, width=1.2)
    wheat(c, 11.5, 3.0, 1.2)
    for dx, dy in ((-0.25, -0.5), (0.0, -0.7), (0.25, -0.5)):
        c.segment((11.5, 3.0), (11.5 + dx, 3.0 + dy), color="#4D7C0F", width=1.0)
    for dx in (0.45, 0.65, 0.85):
        c.circle((11.5 + dx, 2.45), 0.1, color=NITROGEN, width=0.8, fill=tint(NITROGEN, 0.3))
    words(c, 11.87, 1.5, "near the root")
