"""I2, Chapter 4, fig:cfs-model. The gap that point charges give against the measured one, for chromium(III) with four ligands."""

from _i2_04 import page, tint
from _i2_numbers import GAP

from chb.figlib import FULL, figure

COLOURS = "real"
FLUORIDE, CYANIDE = 189.7, 207.1                  # pm: Cr-F of the record 1518171, mean Cr-C of the record 2106310
ROWS = (("[CrF6]3-", r"\mathrm{F^-}", 1), ("[Cr(H2O)6]3+", r"\mathrm{H_2O}", 0), ("[Cr(NH3)6]3+", r"\mathrm{NH_3}", 0), ("[Cr(CN)6]3-", r"\mathrm{CN^-}", 1))
MODEL, FACT = "#64748B", "#B45309"


def model(charge, pm):
    return charge * GAP["[CrF6]3-"][0] * (FLUORIDE / pm) ** 5


@figure("i2-04-model-against-measured", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Pairs of bars for chromium with six fluorides, six water, six ammonia and six cyanides. The model, set to the measured value for fluoride, gives 16,050, 0, 0 "
            "and about 10,300. Measured are 16,050, 17,400, 21,500 and 26,600: the smallest where the model has the largest.")
def model_against_measured(c):
    page(c, FULL, 2.85)
    y, k = 1.35, 5.0 / 28000
    for v in range(0, 25001, 5000):
        c.segment((1.75, y + k * v), (12.6, y + k * v), color="light", width=0.7)
        c.text((1.6, y + k * v), f"{v:,}", pos="left", gap=0)
    for i, (key, words, q) in enumerate(ROWS):
        x = 3.2 + 2.7 * i
        told, seen = model(q, FLUORIDE if i == 0 else CYANIDE), GAP[key][0]
        for dx, v, hue in ((-0.55, told, MODEL), (0.55, seen, FACT)):
            if v:
                c.polygon([(x + dx - 0.45, y), (x + dx + 0.45, y), (x + dx + 0.45, y + k * v), (x + dx - 0.45, y + k * v)], fill=tint(hue, 0.45), color=hue, width=1.0)
            number = f"{round(v, -2) if dx < 0 and i else v:,.0f}"
            c.text((x + dx, y + k * v + 0.22), number, gap=0, color=hue)
        c.label((x, 0.85), words, pos="center", gap=0)
    assert abs(model(1, CYANIDE) - 10350) < 60
    c.segment((1.75, y), (12.6, y), width=1.0)
    c.text((1.75, 6.95), r"gap in cm$^{-1}$", pos="right", gap=0)
    for x, hue, words in ((5.4, MODEL, "point charges"), (8.4, FACT, "measured")):
        c.polygon([(x, 6.82), (x + 0.3, 6.82), (x + 0.3, 7.1), (x, 7.1)], fill=tint(hue, 0.45), color=hue, width=1.0)
        c.text((x + 0.45, 6.95), words, pos="right", gap=0, color=hue)
    c.text((7.2, 0.3), "chromium(III) with six of each", gap=0, color="muted")
