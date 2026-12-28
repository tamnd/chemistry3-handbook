"""M2, Chapter 8, fig:mse-lab-pencil. A pencil bar with six marks, two tips and a multimeter on resistance."""

from _m2_08 import ANTI, ATOM, BACK, FILL, FULL, MARK, figure, page, say


@figure("m2-08-lab-pencil-line", size=(FULL, 2.8), kind="apparatus",
        alt="A sheet of paper with a grey bar and six marks from 0 to 10 centimetres. A red tip stands on the mark 0 and a black tip on the mark 6. Two cables lead to a multimeter "
            "above the paper. Its dial points to the sign for ohm.")
def lab(c):
    page(c, FULL, 2.8)
    c.polygon([(0.5, 0.5), (12.9, 0.5), (12.9, 3.3), (0.5, 3.3)], color="muted", width=0.8, fill="#FBFBF7", layer=BACK)
    x0, w = 1.7, 0.96
    c.polygon([(x0, 1.45), (x0 + 10 * w, 1.45), (x0 + 10 * w, 1.45 + w), (x0, 1.45 + w)], color="#4B5563", width=0.8, fill="#6B7280", layer=FILL)
    for i in range(0, 11, 2):
        c.segment((x0 + i * w, 1.25), (x0 + i * w, 1.45), color="ink", width=0.9, layer=MARK)
        say(c, x0 + i * w, 0.95, str(i) if i < 10 else "10 cm")
    c.rounded_rect(5.2, 4.1, 8.0, 6.7, 0.15, color="ink", fill="#FDE68A", width=1.0, layer=FILL)
    c.polygon([(5.5, 5.75), (7.7, 5.75), (7.7, 6.45), (5.5, 6.45)], color="ink", width=0.7, fill="white", layer=MARK)
    c.text((6.6, 6.1), r"9.9 k$\Omega$")
    c.circle((6.6, 4.95), 0.42, color="ink", width=0.9, fill="white", layer=MARK)
    c.segment((6.6, 4.95), (6.88, 5.23), color="ink", width=1.6, layer=MARK)
    c.text((7.3, 5.35), r"$\Omega$")
    for x, ink, start in ((x0 + 0.12, ANTI, 5.6), (x0 + 6 * w, ATOM, 7.6)):
        side = -1 if ink == ANTI else 1
        c.path([(x, 2.0), (x + 0.28 * side + (0.5 if ink == ANTI else 0), 2.75)], color=ATOM, width=1.0, layer=MARK)
        a = (x + 0.28 * side + (0.5 if ink == ANTI else 0), 2.75)
        b = (a[0] + 0.25, a[1] + 0.95)
        c.segment(a, b, color=ink, width=5.0, layer=MARK)
        c.path([b, (b[0] + 0.1, b[1] + 0.2), (start, 3.92), (start, 4.1)], color=ink, width=1.2, layer=MARK)
    say(c, 9.0, 5.6, "dial on resistance,", "checked by an adult", pos="right")
    say(c, 0.7, 2.95, "paper", pos="right", color="mutedtext")
