"""O3, Chapter 11, fig:ipr-y-ladder. The ladder of Y with alcohols and water on the left, acids on the right."""

from _o3_11 import GREY, OUT, POOR, STRUT, page, words
from chb.figlib import FULL, figure


@figure("o3-11-y-ladder", size=(FULL, 3.35), kind="map",
        alt="A ladder with a rung for each whole number of Y, from minus 2 to plus 3. On the left ethanol stands at minus 2.03, methanol at minus 1.09, 80 percent ethanol at 0, 50 percent ethanol at 1.66, 50 percent methanol at 1.97 and water at 3.49. On the right acetic acid stands at minus 1.64, a mixture of equal parts of acetic and formic acid at 0.76, and one with 90 percent of formic acid at 1.86.")
def views(c):
    page(c, FULL, 3.35)

    def high(y):
        return 3.3 + 1.22 * y

    for x in (6.2, 7.2):
        c.segment((x, high(-2.35)), (x, high(3.75)), color="ink", width=1.4)
    for k in range(-2, 4):
        c.segment((6.2, high(k)), (7.2, high(k)), color="ink", width=1.4)
        c.text((6.7, high(k) + 0.2), f"${k}$" if k <= 0 else f"$+{k}$", color="mutedtext")
    c.text((6.7, 8.2), "$Y$")
    c.text((3.0, 8.2), STRUT + "alcohols and water")
    c.text((10.4, 8.2), STRUT + "with acids")
    for y, t in ((-2.03, "ethanol, −2.03"), (-1.09, "methanol, −1.09"), (0, "80 % ethanol, 0"), (1.40, "50 % ethanol, 1.66"), (2.15, "50 % methanol, 1.97"), (3.49, "water, 3.49")):
        at = float(t.rsplit(" ", 1)[1].replace("−", "-"))
        c.circle((6.2, high(at)), 0.09, fill=POOR, color=POOR)
        c.path([(6.05, high(at)), (5.6, high(y)), (5.45, high(y))], color=GREY, width=0.7)
        c.text((5.35, high(y)), STRUT + t.replace("%", r"\%").replace("−", "$-$"), pos="left", gap=0)
    for at, t in ((-1.64, r"acetic acid, $-$1.64"), (0.757, "acetic and formic acid, half and half, 0.76"), (1.862, r"with 90 \% of formic acid, 1.86")):
        c.circle((7.2, high(at)), 0.09, fill=OUT, color=OUT)
        c.segment((7.35, high(at)), (7.75, high(at)), color=GREY, width=0.7)
        for j, part in enumerate(t.replace("acid, half", "acid,|half").split("|")):
            words(c, 7.85, high(at) - 0.42 * j, part)
