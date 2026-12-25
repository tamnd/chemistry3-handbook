"""O3, Chapter 4, fig:sup-window-of-water. The ruler of water with its two walls, and acids inside and outside."""

from _o3_04 import GREY, POOR, RICH, UNDER, WATER, page, pka, ruler, show, tint, wall, words

from chb.figlib import FULL, figure

H = 2.65
LOW, HIGH = 1.35, 5.75
SEEN = (("hydrogen fluoride", "HF", 2.2), ("acetic acid", "acetic acid", 3.0), ("ammonium ion", r"$\mathrm{NH_4^+}$", 3.9), ("phenol", "phenol", 4.7))
OUTSIDE = (("hydrogen chloride", "HCl", 2.4), ("hydrogen bromide", "HBr", 3.3), ("hydrogen iodide", "HI", 4.4))
WEAK = (("methanol", "methanol", 2.3), ("tert-butanol", show("tert-butanol"), 3.2), ("toluene", "toluene", 4.1))


@figure("o3-04-window-of-water", size=(FULL, H), kind="graph",
        alt="A ruler of pKa from -12 to 42 with a light field from 0 to 14. HF, acetic acid, the ammonium ion and phenol stand inside. HCl, HBr and HI stand "
            "left of the wall at 0, nitric acid just outside it. Methanol, tert-butanol and toluene stand right of the wall at 14.")
def window(c):
    page(c, FULL, H)
    at = ruler(c, 0.5, 12.96, LOW, -12, 42, 6)
    c.polygon([(at(0), LOW), (at(14), LOW), (at(14), HIGH), (at(0), HIGH)], fill=tint(WATER, 0.9), color=None, layer=UNDER)
    wall(c, at(0), LOW, HIGH, -1, depth=0.2)
    wall(c, at(14), LOW, HIGH, 1, depth=0.2)
    words(c, at(7), 6.1, "the window of water", WATER)
    words(c, at(-6.2), 6.1, r"all become $\mathrm{H_3O^+}$", POOR)
    words(c, at(27), 6.1, r"their anions become $\mathrm{OH^-}$", RICH)
    for rows, ink in ((SEEN, "ink"), (OUTSIDE, POOR), (WEAK, RICH)):
        for name, text, y in rows:
            v = pka(name)
            c.segment((at(v), LOW), (at(v), y - 0.2), color=tint(GREY, 0.3), width=0.7)
            c.circle((at(v), LOW), 0.075, fill=ink, color=ink, width=0.6)
            if name == "ammonium ion":                                      # clear of the line of phenol
                words(c, at(v) + 0.1, y, text, ink, "left")
            elif name in ("methanol", "hydrogen bromide"):                       # beside the line, clear of the wall and of the line of HI
                words(c, at(v) - 0.02, y, text, ink, "right")
            else:
                words(c, at(v) + (0.0 if name != "toluene" else -0.35), y, text, ink)
    v = -1.4                                              # nitric acid, table of Reich, page 9
    c.circle((at(v), LOW), 0.075, fill=POOR, color=POOR, width=0.6)
    c.segment((at(v), LOW), (at(v), 5.05), color=tint(GREY, 0.3), width=0.7)
    words(c, at(v) - 0.05, 5.3, r"$\mathrm{HNO_3}$", POOR, "left")
