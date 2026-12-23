"""A1, Chapter 8, fig:rdx-count-four. Four titrations as rows of electrons, each at its last step. The still twin of interactive/count-four-titrations."""

from _a1_08 import ANALYTE, GLASS, STRUT, TITRANT, W, electron, page, tint

from chb.figlib import FULL, figure

H = 3.1
CHAINS = (("oxygen", 4, (("manganese", 2, 2), ("iodine", 2, 2)), "thiosulfate", 1), ("dichromate", 6, (("iodine", 3, 2),), "thiosulfate", 1),
          ("permanganate", 5, (("iodine", 2.5, 2),), "thiosulfate", 1), ("vitamin C", 2, (), "iodine", 2))
for _, z, middle, _, last in CHAINS:
    assert all(n * each == z for _, n, each in middle) and z % last == 0


@figure("a1-08-count-four-titrations", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four rows of electrons and of places for electrons. Oxygen with 4 places goes through manganese and iodine to 4 thiosulfates. Dichromate with 6 places goes through iodine to 6 thiosulfates. "
            "Permanganate with 5 goes through iodine to 5 thiosulfates. Vitamin C with 2 electrons goes to 1 iodine.")
def four(c):
    page(c, FULL, H)
    c.text((0.2, 7.5), STRUT + "one of these", pos="right", color="mutedtext")
    c.text((6.0, 7.5), STRUT + "in the middle", color="mutedtext")
    c.text((W - 0.2, 7.5), STRUT + "stands for", pos="left", color="mutedtext")
    for k, (first, z, middle, last, each) in enumerate(CHAINS):
        y = 6.5 - 1.7 * k
        c.rounded_rect(0.2, y - 0.62, 2.9, y + 0.62, 0.12, color=ANALYTE, width=1.2, fill=tint(ANALYTE, 0.92))
        c.text((1.55, y + 0.27), STRUT + first, color=ANALYTE)
        for j in range(z):
            electron(c, 1.55 + (j - (z - 1) / 2) * 0.33, y - 0.28, full=first == "vitamin C")
        for j, (name, _, _) in enumerate(middle):
            x = 6.0 + (j - (len(middle) - 1) / 2) * 2.3
            c.rounded_rect(x - 1.0, y - 0.36, x + 1.0, y + 0.36, 0.12, color=GLASS, width=0.8, fill="white")
            c.text((x, y), STRUT + name)
        ends = [2.95, *[e for j in range(len(middle)) for e in (4.95 + (j - (len(middle) - 1) / 2) * 2.3, 7.05 + (j - (len(middle) - 1) / 2) * 2.3)], 8.95]
        for a, b in zip(ends[::2], ends[1::2], strict=True):
            c.segment((a + 0.05, y), (b - 0.05, y), color="muted", width=1.0)
        n = z // each
        for j in range(n):
            x = 9.35 + j * 0.37
            c.rounded_rect(x - 0.15 * (1 if each == 1 else 2.2), y - 0.22, x + 0.15 * (1 if each == 1 else 2.2), y + 0.22, 0.06, color=TITRANT, width=0.9, fill=tint(TITRANT, 0.88))
            for i in range(each):
                electron(c, x + (i - (each - 1) / 2) * 0.28, y, 0.095, full=last == "thiosulfate")
        c.text((W - 0.2, y), STRUT + f"{n} {last}", pos="left", color=TITRANT)
