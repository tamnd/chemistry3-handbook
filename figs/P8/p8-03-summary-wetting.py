from _p8_03 import EDGE, FILL, GLASS, GREY, MAIN, MARK, METAL, PULL, STRUT, WATER, WAX, angle_in, area, body, bowl, box, cap, floor, foot, ground, page, posts, tint, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-summary-wetting", size=(FULL, 2.6), kind="drawing",
        alt="Four pictures with a formula below each. A rim: the product gamma times the cosine of the contact angle is the dry solid minus the "
            "covered solid. A rough floor: full valleys multiply it. A narrow tube: it carries the column. Paper: it drives the front, and "
            "the way grows with the root of the time.")
def summary(c):
    page(c, FULL, 2.6)
    y = 2.6
    # a rim
    floor(c, 0.2, 3.2, y, GLASS, 0.35)
    body(c, cap(1.7, y, 1.9, 60), width=1.4)
    angle_in(c, (0.75, y), 60, "left", 0.42)
    c.arrow((2.65, y + 0.04), (3.15, y + 0.04), color=PULL, width=1.8)
    # a rough floor
    x0 = 3.65
    line = [(x0, y - 0.35), *posts(x0 + 0.2, 0.2889, y, 0.35, 10, 0.14), (x0 + 3.0, y - 0.35)]
    x, w = x0 + 1.5, foot(1.0, 118)
    area(c, [(x - w / 2, y - 0.35), (x + w / 2, y - 0.35), (x + w / 2, y), (x - w / 2, y)], WATER, 0.6, FILL)
    body(c, cap(x, y, w, 118), width=1.4)
    ground(c, line, y - 0.6, WAX, "#7A5410", 0.6, width=0.9)
    # a tube
    x0, x, r = 7.1, 8.4, 0.2
    box(c, x0, 2.0, x0 + 2.6, 2.75, WATER, 0.72)
    c.segment((x0, 2.75), (x0 + 2.6, 2.75), color=EDGE, width=1.3, layer=FILL)
    tube(c, x, 2.2, 5.6, r, 0.12)
    m = bowl(x, 4.9, r, 3)
    area(c, [(x - r, 2.2), (x + r, 2.2), *m[::-1]], WATER, 0.6, FILL)
    c.path(m, color=EDGE, width=1.3, layer=MARK)
    c.arrow((x + 0.65, 2.75), (x + 0.65, 4.75), color=GREY, width=0.9, both=True)
    c.label((x + 0.7, 3.75), "h", pos="right")
    # paper
    x0 = 10.3
    c.path([(x0 + 0.9, 2.2), (x0 + 1.9, 2.2), (x0 + 1.9, 5.6), (x0 + 0.9, 5.6)], closed=True, color=METAL, width=0.9, fill="#FBFAF6", layer=FILL)
    box(c, x0, 2.0, x0 + 2.8, 2.75, WATER, 0.72)
    c.segment((x0, 2.75), (x0 + 2.8, 2.75), color=EDGE, width=1.3, layer=FILL)
    c.path([(x0 + 0.91, 2.21), (x0 + 1.89, 2.21), (x0 + 1.89, 4.6), (x0 + 0.91, 4.6)], closed=True, color=None, fill=tint(WATER, 0.6), layer=MAIN)
    for k in range(1, 5):
        h = 2.75 + 1.85 * (k / 4) ** 0.5
        c.segment((x0 + 0.9, h), (x0 + 1.9, h), color=EDGE, width=1.2, layer=MARK)
        c.text((x0 + 2.0, h), STRUT + (f"{k} min" if k == 1 else f"{k}"), pos="right")
    for x, words, formula in ((1.7, "a rim", r"\gamma_\mathrm{sg}-\gamma_\mathrm{sl}"), (5.15, "a rough floor", r"\gamma\cos\theta_\mathrm{c}^* = r_\mathrm{w}\,\gamma\cos\theta_\mathrm{c}"),
                              (8.4, "a tube", r"h = \dfrac{2\,\gamma\cos\theta_\mathrm{c}}{\rho g r}"), (11.7, "paper", r"L^2 = \dfrac{\gamma\cos\theta_\mathrm{c}\,r\,t}{2\eta}")):
        c.text((x, 1.45), STRUT + words)
        c.text((x, 0.65), "$" + formula + "$" if x != 1.7 else r"$\gamma\cos\theta_\mathrm{c} = " + formula + "$")
