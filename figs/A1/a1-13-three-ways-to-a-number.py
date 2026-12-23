"""A1, Chapter 13, fig:ubg-three-ways. A scatter, a certificate and a limit, each with its way to a standard uncertainty."""

from _a1_13 import END, IODINE, REPEATS, STRUT, W, dot, page, sheet, tint, whisker
from chb.figlib import FULL, figure

H = 2.35


@figure("a1-13-three-ways-to-a-number", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three panels. You repeat: five points and a bar of the standard deviation, u is s divided by the root of n. You read a certificate: a paper with U and k, u is U divided by k. "
            "You read a limit: a flat box from minus to plus the limit, u is the limit divided by the root of three.")
def ways(c):
    page(c, FULL, H)
    wide = (W - 0.6) / 3
    mid = [0.1 + wide / 2 + k * (wide + 0.2) for k in range(3)]
    for x, head, formula, colour in zip(mid, ("you repeat", "you read a certificate", "you read a limit"),
                                        (r"$u = s/\sqrt{n}$", r"$u = U/k$", r"$u = \text{limit}/\sqrt{3}$"), (REPEATS, IODINE, END), strict=True):
        c.rounded_rect(x - wide / 2, 1.25, x + wide / 2, 5.0, 0.1, fill="white", color="light", width=0.8)
        c.text((x, 5.45), STRUT + head)
        c.rounded_rect(x - 1.5, 0.2, x + 1.5, 0.95, 0.1, fill=tint(colour, 0.85), color=colour, width=1.1)
        c.text((x, 0.57), formula)
    x = mid[0]
    for k, z in enumerate((0.1, -0.75, 0.55, -0.3, 0.85)):
        dot(c, (x - 1.45 + 0.5 * k, 3.1 + z), REPEATS)
    whisker(c, (x + 1.25, 3.19 - 0.65), (x + 1.25, 3.19 + 0.65), REPEATS)
    c.text((x + 1.4, 3.19), "$s$", pos="right")
    c.text((x - 0.45, 1.65), STRUT + "five runs", color="mutedtext")
    x = mid[1]
    sheet(c, x - 1.6, 1.6, x + 1.6, 4.65)
    c.text((x, 4.15), STRUT + "Certificate")
    c.text((x, 3.1), r"$100.0 \pm 0.8\ \mathrm{mg/L}$")
    c.text((x, 2.3), r"$k = 2$")
    x = mid[2]
    c.polygon([(x - 1.35, 2.5), (x + 1.35, 2.5), (x + 1.35, 3.9), (x - 1.35, 3.9)], fill=tint(END, 0.8), color=END, width=1.2)
    c.segment((x, 2.5), (x, 3.9), color=END, width=0.8, dash="dashed")
    c.text((x, 4.35), STRUT + "every place as likely", color="mutedtext")
    c.text((x - 1.35, 2.05), "$-\\text{limit}$")
    c.text((x + 1.35, 2.05), "$+\\text{limit}$")
