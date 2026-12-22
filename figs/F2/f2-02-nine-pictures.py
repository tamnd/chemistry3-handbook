"""F2, Chapter 2, fig:lbl-nine-pictures. The nine pictograms, each with its code and its kind of harm in short words."""

from _f2_ghs import pictogram

from chb.figlib import FULL, figure

COLOURS = "real"

ROWS = [
    (5.75, [("GHS01", "explodes"), ("GHS02", "burns"), ("GHS03", "makes fire worse"), ("GHS04", "gas under pressure")]),
    (1.95, [("GHS05", "eats into skin, eyes and metal"), ("GHS06", "poisons, in a small amount"), ("GHS07", "harms or irritates"),
            ("GHS08", "harms deep in the body"), ("GHS09", "harms life in water")]),
]


@figure("f2-02-nine-pictures", size=(FULL, 3.05), kind="drawing",
        alt="Nine red diamonds. GHS01 exploding bomb: explodes. GHS02 flame: burns. GHS03 flame over circle: makes fire worse. GHS04 gas "
            "cylinder: gas under pressure. GHS05 corrosion: eats into skin, eyes and metal. GHS06 skull and crossbones: poisons, in a small "
            "amount. GHS07 exclamation mark: harms or irritates. GHS08 health hazard: harms deep in the body. GHS09 environment: harms life in water.")
def nine(c):
    c.view(0, 13.4, -0.45, 7.25)
    for y, row in ROWS:
        w = 13.4 / len(row)
        for i, (code, words) in enumerate(row):
            x = (i + 0.5) * w
            pictogram(c, x, y, 1.12, code)
            c.text((x, y - 1.4), code, color="muted", gap=0)
            lines = [words]
            if len(words) > 18:
                k = min((j for j, ch in enumerate(words) if ch == " "), key=lambda j: abs(j - len(words) / 2))
                lines = [words[:k], words[k + 1:]]
            for j, line in enumerate(lines):
                c.text((x, y - 1.82 - 0.4 * j), line, gap=0)
