"""I2, Chapter 9, fig:hsb-metals. The classes of the metals, as this chapter fixed them before it counted."""

from _i2_09 import CLASS_HUE, CLASSES, STRUT, metals, page, tint

from chb.figlib import FULL, figure


@figure("i2-09-metals-by-class", size=(FULL, 1.8), aspect="auto", kind="periodic-table",
        alt="The periods 3 to 6 of the periodic table up to group 14. Hard, H: sodium, magnesium, aluminium, potassium, calcium, titanium, chromium, manganese, iron(III). "
            "Middle, M: iron(II), cobalt, nickel, copper(II), zinc, tin, lead. Soft, S: copper(I), palladium, silver, cadmium, platinum, gold, mercury.")
def classes(c):
    page(c, FULL, 1.8)
    words = {}
    for letter, some in CLASSES.items():
        for s in some:
            if s != "Li":
                words[s] = words.get(s, "") + (" " if s in words else "") + letter
    assert words["Fe"] == "H M" and words["Cu"] == "M S" and sum(len(w.split()) for w in words.values()) == 23
    assert metals(c, 0.28, 0.95, words, {s: CLASS_HUE[w[-1] if s == "Cu" else w[0]] for s, w in words.items()}) == len(words)
    for x, k, say in ((1.0, "H", "hard"), (4.6, "M", "in the middle"), (9.2, "S", "soft")):
        c.polygon([(x, 0.25), (x + 0.5, 0.25), (x + 0.5, 0.67), (x, 0.67)], fill=tint(CLASS_HUE[k], 0.78), color="muted", width=0.6)
        c.text((x + 0.25, 0.46), r"\textbf{" + k + "}", gap=0, color=CLASS_HUE[k])
        c.text((x + 0.7, 0.46), STRUT + say, pos="right", gap=0)
