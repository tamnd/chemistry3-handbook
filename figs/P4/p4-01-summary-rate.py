"""P4, Chapter 1, fig:rat-summary-rate. The way from the signal to the rate: what you must know, and what goes wrong."""

from _p4_01 import BACK, FORWARD, FULL, page, tint

from chb.figlib import figure

LAYERS = (("signal", "S"), ("amount", "n"), ("extent", "\\xi"), ("rate", "r"))
KNOW = (("what one mole", "does to the signal"), ("the coefficient in", "the written equation"), ("the slope of the", "extent, the volume"))
TRAP = (("a pair counts as one,", "a voltage is a logarithm,", "a sensor is late"), ("another equation gives", "another number"),
        ("near points are noisy,", "far points are wrong,", "a chord is too low"))


@figure("p4-01-summary-rate", size=(FULL, 2.35), kind="graph",
        alt="Four boxes in a row with arrows: signal, amount, extent, rate. Above each arrow stands what you must know, and below it what goes "
            "wrong. First step: what one mole does to the signal; a pair counts as one, a voltage is a logarithm, a sensor is late. Second "
            "step: the coefficient; another equation gives another number. Third step: the slope and the volume; near points are noisy, far "
            "points are wrong, a chord is too low.")
def way(c):
    page(c, FULL, 2.35)
    xs, w, y = [0.95 + 3.85 * i for i in range(4)], 0.82, 3.1
    for x, (word, letter) in zip(xs, LAYERS, strict=True):
        c.rounded_rect(x - w, y - 0.6, x + w, y + 0.6, 0.12, color=FORWARD, width=1.1, fill=tint(FORWARD, 0.88))
        c.text((x, y + 0.24), word, pos="center")
        c.label((x, y - 0.25), letter, pos="center")
    for i in range(3):
        a, b = xs[i] + w + 0.08, xs[i + 1] - w - 0.08
        m = (a + b) / 2
        c.arrow((a, y), (b, y), width=1.3)
        for k, line in enumerate(KNOW[i]):
            c.text((m, 5.1 - 0.45 * k), line, pos="center", color=FORWARD)
        for k, line in enumerate(TRAP[i]):
            c.text((m, 1.75 - 0.45 * k), line, pos="center", color=BACK)
    c.text((0.05, 5.65), "you must know", pos="right", gap=0, color="muted")
    c.text((0.05, 0.35), "it goes wrong when", pos="right", gap=0, color="muted")
