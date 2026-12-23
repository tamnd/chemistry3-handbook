"""A2, Chapter 2, fig:mas-not-there. Tetrachloromethane: the place of the molecular ion at 152 is empty."""

from _a2_02 import FULL, GREY, STRUT, figure, mass, page, record, tex


@figure("a2-02-ion-that-is-not-there", size=(FULL, 2.85), aspect="auto", kind="spectrum",
        alt="The mass spectrum of tetrachloromethane from m/z 30 to 160. Three tall bars stand at 117, 119 and 121, and smaller "
            "groups at 82 and 84, at 47 and 49, and at 35 and 37. At 152 there is a dashed frame with nothing in it, with the words: "
            "here the whole molecule would stand.")
def not_there(c):
    page(c, FULL, 2.85)
    peaks = record("CCL4", 3)
    s = mass(c, (0.5, 13.0, 1.35, 6.3), peaks, 28, 162, range(40, 161, 20), width=2.0)
    for at, words, dx in ((35, "35", -0.05), (47, "47", 0), (82, "82", -0.15), (84, "84", 0.28), (117, "117", -0.28), (119, "119", 0.05), (121, "121", 0.12)):
        s.name(at, max(h for m, h in peaks if round(m) == at) / 100, words, dx=dx)
    x = s.x(152)
    c.rounded_rect(x - 0.42, 1.42, x + 0.42, 5.0, 0.1, color=GREY, width=1.0, dash="dashed")
    c.text((x - 0.15, 6.55), STRUT + "here the whole")
    c.text((x - 0.15, 6.1), STRUT + "molecule would stand")
    c.text((x, 3.2), STRUT + r"\textbf{?}", size="large", color="mutedtext")
    c.text((s.x(107), 4.6), STRUT + tex("CCl3", "+"))
    c.text((s.x(72), 2.6), STRUT + tex("CCl2", "+"))
