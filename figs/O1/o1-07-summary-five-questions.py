"""O1, Chapter 7, fig:hil-summary-five-questions. Five questions for a profile, each with its picture."""

from _o1_07 import HIGH, HILL, LOW, STRUT, WARM, crossing, page, tint, two_curves, way

from chb.figlib import FULL, figure

WORDS = (("1", ("how high is the", "highest pass?")), ("2", ("how far down", "is the end?")), ("3", ("a pass", "or a valley?")),
         ("4", ("is there a", "second way?")), ("5", ("which valley", "is near?")))


@figure("o1-07-summary-five-questions", size=(FULL, 3.6), kind="drawing",
        alt="Five small profiles, each with a question. How high is the highest pass? How far down is the end? A pass or a valley? Is there a second way? Which valley is near?")
def five(c):
    page(c, FULL, 3.6)
    for n, (number, lines) in enumerate(WORDS):
        x = 0.1 + 4.5 * (n % 3) + (2.25 if n > 2 else 0)
        y = 4.75 - 4.6 * (n // 3)
        c.rounded_rect(x, y, x + 4.25, y + 4.3, 0.1, color="light", width=0.8)
        for k, t in enumerate(lines):
            c.text((x + 2.12, y + 0.85 - 0.43 * k), STRUT + t, pos="center")
        c.text((x + 0.3, y + 3.95), number, pos="center", color=HILL)
        b = y + 2.0
        if n == 0:
            way(c, (x + 0.7, x + 1.5, x + 2.1, x + 2.8, x + 3.6), (b, b + 1.1, b + 0.7, b + 1.75, b - 0.4), half=0.3)
            c.segment((x + 1.0, b), (x + 2.9, b), color="muted", width=0.5, dash="dashed")
            c.arrow((x + 2.8, b), (x + 2.8, b + 1.75), color=WARM, width=1.4)
        elif n == 1:
            way(c, (x + 0.8, x + 1.9, x + 3.3), (b + 0.4, b + 1.7, b - 0.5), half=0.4)
            c.segment((x + 1.2, b + 0.4), (x + 3.4, b + 0.4), color="muted", width=0.5, dash="dashed")
            c.arrow((x + 3.3, b + 0.4), (x + 3.3, b - 0.5), color=WARM, width=1.4)
        elif n == 2:
            way(c, (x + 0.7, x + 1.5, x + 2.1, x + 2.8, x + 3.6), (b, b + 1.6, b + 0.7, b + 1.4, b - 0.4), half=0.3)
            for p, q, ink in ((x + 1.5, b + 1.6, WARM), (x + 2.1, b + 0.7, LOW)):
                c.circle((p, q + 0.14), 0.12, color=ink, fill=tint(ink, 0.4), width=0.9)
        elif n == 3:
            way(c, (x + 0.65, x + 1.35, x + 2.12, x + 2.9, x + 3.6), (b - 0.4, b + 1.0, b, b + 1.6, b - 0.2), half=0.3)
            c.arrow((x + 1.95, b + 0.35), (x + 1.45, b + 1.3), color=LOW, width=1.4)
            c.arrow((x + 2.3, b + 0.35), (x + 2.75, b + 1.75), color=HIGH, width=0.8)
        else:
            pts = [(x + 0.6 + 3.0 * i / 60, b - 0.5 + 0.0185 * two_curves(75, 38, i / 60)) for i in range(61)]
            c.path(pts, color=HILL, width=1.6)
            place, high = crossing(75, 38)
            c.circle((x + 0.6 + 3.0 * place, b - 0.5 + 0.0185 * high), 0.12, color=WARM, fill=tint(WARM, 0.4), width=0.9)
            c.circle((x + 3.6, b - 0.5 + 0.0185 * 75), 0.12, color=LOW, fill=tint(LOW, 0.4), width=0.9)
