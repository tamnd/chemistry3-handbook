"""B2, Chapter 4, fig:nad-lab-sums. The steps in kJ/mol from the strips and from the table."""

from _b2_04 import ELECTRON, SMALL, F, Plot, lines, page, rect, say, tint
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-04-lab-sums", size=(FULL, H), kind="graph",
        alt="Pairs of bars for five steps. NADH to ubiquinone: 75.3 from the strip and 75.3 from the table. Ubiquinone to cytochrome c: 35.7 and "
            "34.7. Cytochrome c to oxygen: 109.0 and 110.0. The three in a row: 221.9 and 220.0. NADH to lactate: 25.1 and 25.1 kilojoules per mole.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.4, 1.75, 13.1, 5.9), (0, 5), (0, 250))
    p.axes((), range(0, 251, 50), "", "kJ/mol", grid=True)
    made = [(3.90, 0.39), (1.85, 0.18), (5.65, 0.57), (11.50, 1.14), (1.30, 0.13)]
    names = [("NADH to", "ubiquinone"), ("ubiquinone to", "cytochrome c"), ("cytochrome c", "to oxygen"), ("the three", "in a row"), ("NADH to", "lactate")]
    k = 2 * F * 0.1
    for i, ((cm, v), words) in enumerate(zip(made, names, strict=True)):
        for j, (value, ink) in enumerate(((k * cm, "#B45309"), (2 * F * v, ELECTRON))):
            x0, y0 = p.at(i + 0.14 + 0.37 * j, 0)
            x1, y1 = p.at(i + 0.47 + 0.37 * j, value)
            rect(c, x0, y0, x1, y1, tint(ink, 0.6), ink, 0.9)
            say(c, (x0 + x1) / 2, y1 + 0.2, f"{value:.1f}", size=SMALL)
        lines(c, p.u(i + 0.5), 1.42, words, line=0.4)
    for x, words, ink in ((2.2, "from the strips", "#B45309"), (5.2, "from the volts", ELECTRON)):
        rect(c, x, 0.28, x + 0.36, 0.56, tint(ink, 0.6), ink, 0.9)
        say(c, x + 0.5, 0.42, words, "right")
