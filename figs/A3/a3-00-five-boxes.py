"""A3, front matter: the five boxes in six instruments."""

from _a3 import five
from _a3_14 import INK, METAL, PART, page, rect, tint, words
from chb.figlib import FULL, figure

ROWS = (("spectrometer", (["lamp"], ["a clear cup"], ["grating", "and slit"], ["photodiode"], ["share of", "the light"])),
        ("flame", (["lamp of the", "same metal"], ["spray in", "the flame"], ["grating", "and slit"], ["light meter"], ["share of", "the light"])),
        ("liquid column", (["pump"], ["a drop in", "a loop"], ["a tube full", "of powder"], ["lamp and", "photodiode"], ["time and", "area"])),
        ("mass spectrometer", (["makes ions"], ["gas or", "fine drops"], ["electric", "fields"], ["counts ions"], ["mass for", "each charge"])),
        ("electrode", (["the sample", "itself"], ["a cup of", "water"], ["a thin skin", "of glass"], ["voltmeter"], ["volts"])),
        ("two pans", (["heater"], ["a few mg", "of a solid"], ["the melting", "itself"], ["two ther-", "mometers"], ["area of", "a hill"])))


@figure("a3-00-five-boxes", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A row of five boxes with the words source, sample, selector, detector and number. Under it a table says what stands in each "
            "box in six instruments: a spectrometer, a flame, a liquid column, a mass spectrometer, an electrode and two pans in an oven. "
            "A bar under all of them has the question of the volume: what would the number be if the substance were not there?")
def five_boxes(c):
    page(c, FULL, 3.5)
    at = five(c, 3.1, 13.45, 8.25, h=0.8, gap=0.32)
    for p, (x, _) in at.items():
        rect(c, x - 0.95, 1.25, x + 0.95, 7.7, tint(PART[p], 0.93), None)
    for k, (name, cells) in enumerate(ROWS):
        y = 7.15 - 1.06 * k
        words(c, 0.1, y, name, pos="right")
        for (x, _), t in zip(at.values(), cells, strict=True):
            for j, s in enumerate(t):
                words(c, x, y + 0.2 * (len(t) - 1) - 0.4 * j, s)
        if k:
            c.segment((0.1, y + 0.53), (13.45, y + 0.53), color=METAL, width=0.5)
    rect(c, 0.1, 0.15, 13.45, 0.9, tint(INK, 0.85), INK)
    words(c, 6.78, 0.52, "What would the number be if the substance were not there?")
