"""F6, Chapter 9, fig:crd-meyer-table. Meyer's table of 1870 with the numbers of the transcription at Le Moyne College; the places are those of the transcription."""

from _f6_09 import FULL, GREY, SLIP, SOFT, W, box, figure, page, say, tint

ROWS = (("", "B 11.0", "Al 27.3", "", "-", "", "?In 113.4", "Tl 202.7", ""), ("", "", "", "-", "", "-", "", "-", ""), ("", "C 11.97", "Si 28", "", "-", "", "Sn 117.8", "", "Pb 206.4"),
        ("", "", "", "Ti 48", "", "Zr 89.7", "", "-", ""), ("", "N 14.01", "P 30.9", "", "As 74.9", "", "Sb 122.1", "", "Bi 207.5"), ("", "", "", "V 51.2", "", "Nb 93.7", "", "Ta 182.2", ""),
        ("", "O 15.96", "S 31.98", "", "Se 78", "", "Te 128?", "", "-"), ("", "", "", "Cr 52.4", "", "Mo 95.6", "", "W 183.5", ""), ("-", "F 19.1", "Cl 35.38", "", "Br 79.75", "", "J 126.5", "", "-"),
        ("", "", "", "Mn 54.8", "", "Ru 103.5", "", "Os 198.6?", ""), ("", "", "", "Fe 55.9", "", "Rh 104.1", "", "Ir 196.7", ""), ("", "", "", "Co, Ni 58.6", "", "Pd 106.2", "", "Pt 196.7", ""),
        ("Li 7.01", "Na 22.99", "K 39.04", "", "Rb 85.2", "", "Cs 132.7", "", "-"), ("", "", "", "Cu 63.3", "", "Ag 107.66", "", "Au 196.2", ""),
        ("?Be 9.3", "Mg 23.9", "Ca 39.9", "", "Sr 87.0", "", "Ba 136.8", "", "-"), ("", "", "", "Zn 64.9", "", "Cd 111.6", "", "Hg 199.8", ""))


@figure("f6-09-meyer-1870", size=(FULL, 2.85), aspect="auto", kind="periodic-table",
        alt="Sixteen lines and nine columns. Boron 11.0, aluminium 27.3, an empty place, indium 113.4 with a question mark in orange, thallium 202.7. Carbon, silicon 28, an empty place, tin 117.8, lead 206.4. "
            "Below are the families of nitrogen, oxygen, fluorine, lithium and beryllium, with the lines of the heavy metals between them. Empty places are dashed.")
def meyer(c):
    page(c, FULL, 2.85)
    w, h = (W - 0.1) / 9, 0.445
    for i, row in enumerate(ROWS):
        for j, words in enumerate(row):
            if not words:
                continue
            x, y = 0.05 + w * j, 7.18 - h * i
            gap, indium = words == "-", "In" in words
            main = i % 2 == 0 and i != 10
            box(c, x + 0.03, y - h + 0.04, x + w - 0.03, y, GREY if gap else SLIP if indium else SOFT, "white" if gap else tint(SLIP, 0.85) if indium else "#EEF2FB" if main else "white",
                1.2 if indium else 0.7, "dashed" if gap else "solid", r=0.05)
            if not gap:
                say(c, x + w / 2, y - h / 2 + 0.02, words, color=SLIP if indium else "ink")
