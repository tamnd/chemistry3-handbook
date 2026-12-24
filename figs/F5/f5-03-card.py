"""F5, Chapter 3, Section 4: a number without a name, three settings, the card beside the data, a photograph, and what is missing."""

from _f5_03 import (CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, Plot, card, code, cross, lines, page, text_of, tick, tint, tt)

from chb.figlib import FILL, FULL, figure

ENDS = {30: "EA030303", 60: "EA030305", 90: "EA030307"}


def record(energy):
    """The peaks of one record of caffeine as (m/z, relative height), and the lines as they stand in the file."""
    rows = text_of("data", "F5", "three-spectra", "extract", f"MSBNK-Eawag-{ENDS[energy]}.txt")
    assert any("COLLISION_ENERGY" in r and str(energy) in r for r in rows)
    k = next(i for i, r in enumerate(rows) if r.startswith("PK$PEAK"))
    peaks = rows[k + 1:rows.index("//")]
    return [(float(p.split()[0]), int(p.split()[2])) for p in peaks], peaks


@figure("f5-03-number-without-a-name", size=(FULL, 2.15), kind="drawing",
        alt="In the middle the number 0.412. Around it seven cards with what it needs: what was measured, on which sample, with which instrument and setting, in which unit, when, by whom, and what others may do with it.")
def without_name(c):
    page(c, FULL, 2.15)
    words = (("what?", "absorbance"), ("which sample?", "blue solution, glass 2"), ("instrument?", "lamp box, 630 nm"), ("which unit?", "none, a ratio"),
             ("when?", "2026-05-05"), ("by whom?", "M. T."), ("who may use it?", "everybody, CC BY 4.0"))
    c.text((6.73, 2.75), tt("0.412"), size="Huge")
    places = [(2.05, 4.65), (6.73, 4.65), (11.4, 4.65), (2.05, 2.75), (11.4, 2.75), (4.1, 0.8), (9.4, 0.8)]
    for (x, y), (ask, say) in zip(places, words, strict=True):
        w = 2.0
        card(c, x - w, y - 0.62, x + w, y + 0.62, color=CHOSEN, width=1.1)
        c.text((x, y + 0.27), STRUT + ask, color=CHOSEN)
        c.text((x, y - 0.27), STRUT + say, size=FINE)
    for p, q in (((6.73, 3.95), (6.73, 3.3)), ((4.15, 3.95), (5.4, 3.3)), ((9.3, 3.95), (8.1, 3.3)), ((4.15, 2.75), (5.1, 2.75)), ((9.3, 2.75), (8.4, 2.75)), ((5.0, 1.5), (5.8, 2.2)), ((8.5, 1.5), (7.7, 2.2))):
        c.arrow(p, q, color="muted", width=1.1)


@figure("f5-03-three-settings", size=(FULL, 3.0), kind="spectrum",
        alt="Three mass spectra of caffeine under each other, m/z from 40 to 210. At 30 percent there are two lines and the largest is at 195. At 60 percent there are ten; the largest is at 138 and the one at 195 has 443 of 999. "
            "At 90 percent there are thirteen, the largest at 138, and none at 195.")
def three_settings(c):
    page(c, FULL, 3.0)
    h = 1.65
    for k, energy in enumerate(ENDS):
        peaks, _ = record(energy)
        assert len(peaks) == {30: 2, 60: 10, 90: 13}[energy] and max(v for _, v in peaks) == 999
        y = 5.35 - 2.2 * k
        p = Plot(c, (1.2, y, 10.4, y + h), (40, 210), (0, 1080))
        p.axes((50, 100, 150, 200) if k == 2 else (), (0, 999), "m/z, the mass of the piece for one charge" if k == 2 else "", "relative height" if k == 0 else "")
        for m, v in peaks:
            c.segment(p.at(m, 0), p.at(m, v), color="ink", width=1.6)
        for m, v in peaks:
            if int(m) in (195, 138) and v > 100:
                a, b = p.at(m, v)
                side = -1 if int(m) == 195 else 1
                c.text((a + 0.12 * side, b - 0.18), f"{m:.3f}", size=FINE, pos="right" if side > 0 else "left", gap=0)
        c.text((10.65, y + h - 0.25), STRUT + rf"energy {energy} \%", pos="right", gap=0, color=CHOSEN)
        c.text((10.65, y + h - 0.7), STRUT + f"{len(peaks)} lines", pos="right", gap=0, size=FINE)
        if energy == 90:
            a, b = p.at(195.09, 0)
            c.text((a, b + 0.33), STRUT + "gone", size=FINE, color=LOST)


@figure("f5-03-card-beside-the-data", size=(FULL, 3.25), kind="drawing",
        alt="A card for the file vo201.csv. In black, from the file: title pvo201, sample Start, time in min, reading A, date 08-12-20 18:27. In blue, from the words beside the files: enzyme beta-lactamase P99, 0.6 nanomole per litre, dye nitrocefin, 462 nm, 30 degrees Celsius, pH 8.2, a reading each 0.5 s, "
            "licence CC BY 4.0, source Zenodo 10059024. Marked with a question mark and left open: the person, and the order of the date.")
def card_beside(c):
    page(c, FULL, 3.25)
    c.polygon([(0.1, 0.1), (13.36, 0.1), (13.36, 8.1), (0.1, 8.1)], fill=PAPER, color="muted", width=0.9, layer=FILL)
    c.text((0.5, 7.7), tt("vo201.txt"), pos="right", gap=0)
    c.text((3.2, 7.7), STRUT + "the card for vo201.csv", pos="right", gap=0, size=FINE, color=RAW)
    c.segment((0.1, 7.35), (13.36, 7.35), color="muted", width=0.7)
    F, W, Q = "ink", CHOSEN, LOST
    left = (("title", "pvo201", F), ("sample", "Start", F), ("column 1", "time in min", F), ("column 2", "A, without a unit", F), ("readings", "133, each 0.5 s", F), ("date", "08-12-20 18:27", F), ("day first?", "?", Q), ("person", "?", Q))
    right = (("enzyme", r"$\beta$-lactamase P99", W), ("how much", "0.6 nmol/L", W), ("dye", "nitrocefin", W), ("wavelength", "462 nm", W), ("temperature", r"30 $^\circ$C", W), ("pH", "8.2", W), ("licence", "CC BY 4.0", W), ("source", "Zenodo 10059024", W))
    for x, x2, rows in ((0.5, 2.6, left), (7.1, 9.5, right)):
        for k, (name, value, colour) in enumerate(rows):
            y = 6.85 - 0.76 * k
            c.text((x, y), STRUT + name, pos="right", gap=0, color=RAW)
            if value == "?":
                c.rounded_rect(x2 - 0.05, y - 0.28, x2 + 3.4, y + 0.28, 0.08, color=LOST, width=1.3, dash="dashed", fill="white", layer=FILL)
                c.text((x2 + 0.2, y), STRUT + "?", color=LOST)
            else:
                c.text((x2, y), STRUT + value, pos="right", gap=0, color=colour)
    c.text((0.5, 0.5), STRUT + "black: in the file", pos="right", gap=0, size=FINE)
    c.text((4.4, 0.5), STRUT + "blue: in the words beside the files", pos="right", gap=0, size=FINE, color=CHOSEN)
    c.text((9.95, 0.5), STRUT + "?: not found, left open", pos="right", gap=0, size=FINE, color=LOST)


@figure("f5-03-photo-knows", size=(FULL, 2.1), kind="drawing",
        alt="Left a photograph of a glass with blue water. Right the head of its file with invented values: time 2026-05-05 14:12, exposure time 1/60 s, sensitivity ISO 200, model of the phone, and the place, which is marked with the words: take it out before you share the file.")
def photo(c):
    page(c, FULL, 2.1)
    c.polygon([(0.2, 0.6), (4.6, 0.6), (4.6, 4.9), (0.2, 4.9)], fill="#F3EFE6", color="ink", width=1.2, layer=FILL)
    c.polygon([(0.2, 0.6), (4.6, 0.6), (4.6, 1.7), (0.2, 1.7)], fill="#D9CDB8", color=None, layer=FILL)
    c.polygon([(1.65, 1.2), (3.15, 1.2), (3.32, 3.2), (1.48, 3.2)], fill="#8FB8E8", color=None, layer=FILL)
    c.path([(1.4, 4.1), (1.65, 1.2), (3.15, 1.2), (3.4, 4.1)], color="ink", width=1.3)
    c.text((2.4, 0.25), STRUT + "the picture", size=FINE)
    c.arrow((4.85, 2.75), (5.55, 2.75), color="muted", width=1.4)
    rows = (("time", "2026-05-05 14:12", "ink"), ("exposure time", "1/60 s", CHOSEN), ("sensitivity", "ISO 200", CHOSEN), ("model", "the name of the phone", "ink"), ("place", "north ..., east ...", LOST))
    card(c, 5.75, 0.6, 13.3, 4.9)
    for k, (name, value, colour) in enumerate(rows):
        y = 4.45 - 0.72 * k
        c.text((6.05, y), STRUT + name, pos="right", gap=0, color=RAW)
        c.text((8.7, y), STRUT + value, pos="right", gap=0, color=colour)
    c.text((6.05, 0.95), STRUT + "Take the place out before you share the file.", pos="right", gap=0, size=FINE, color=LOST)
    c.text((9.5, 0.25), STRUT + "the head of its file (invented)", size=FINE)


@figure("f5-03-error-file-is-data", size=(FULL, 1.95), kind="drawing",
        alt="Left, with a cross, the owner of the file: beside 0.412 stand, in a dashed cloud, the words blue solution, second glass, 630 nm, Tuesday, which are only in the head of the owner. Right, with a tick, the stranger: 0.412 and nothing else.")
def error_file(c):
    page(c, FULL, 1.95)
    for x, name, words, mark in ((0.1, "the owner sees", "It says everything.", cross), (6.9, "the stranger sees", "A number, and no more.", tick)):
        card(c, x, 0.1, x + 6.45, 4.85, fill="#FBFCFD")
        c.text((x + 0.35, 4.45), STRUT + name, pos="right", gap=0)
        c.polygon([(x + 0.35, 1.25), (x + 2.35, 1.25), (x + 2.35, 3.85), (x + 0.35, 3.85)], fill=PAPER, color="muted", width=0.9, layer=FILL)
        c.text((x + 1.35, 2.55), tt("0.412"), size="large")
        mark(c, x + 0.55, 0.62)
        c.text((x + 0.95, 0.62), STRUT + words, pos="right", gap=0, color=LOST if mark is cross else GOOD)
    c.rounded_rect(2.85, 1.25, 6.3, 3.85, 0.45, color=LOST, width=1.3, dash="dashed", fill=tint(LOST, 0.92), layer=FILL)
    lines(c, 3.15, 3.35, ["blue solution,", "second glass,", "630 nm, Tuesday"], step=0.5, color=LOST)
    c.text((3.15, 1.65), STRUT + "only in the memory", pos="right", gap=0, size=FINE)
    for k in range(4):
        c.text((9.7 + 0.8 * k, 2.55), "?", size="Large", color=RAW)


@figure("f5-03-check-missing", size=(4.25, 1.75), kind="drawing",
        alt="A sheet with seven lines: sample;blue 3, instrument;lamp box 2, date;04-05-26, nm;A, 500;0.112, 520;0.236, 540;0.351.")
def check_missing(c):
    page(c, 4.25, 1.75)
    code(c, 2.3, 4.35, ["sample;blue 3", "instrument;lamp box 2", "date;04-05-26", "nm;A", "500;0.112", "520;0.236", "540;0.351"], 6.2, step=0.56)


@figure("f5-03-problem-mass-spectrum", size=(4.5, 2.6), kind="drawing",
        alt="The end of the record EA030305 as text: a line of names, ten lines with a place, a signal and a relative signal, from 56.0494 7588.5 5 to 195.0877 570716.5 443, and two strokes as the end.")
def problem_mass(c):
    page(c, 4.5, 2.6)
    _, peaks = record(60)
    assert len(peaks) == 10 and peaks[8].split() == ["138.0662", "1284951.9", "999"]
    code(c, 1.6, 6.5, ["PK$PEAK: m/z int. rel.int.", *peaks, "//"], 8.2, step=0.51)
