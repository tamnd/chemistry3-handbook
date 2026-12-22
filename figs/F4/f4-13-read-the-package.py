"""F4, Chapter 13, fig:wor-package. Where the brand and the public name stand on a package."""

from _f4_world import COUNT, MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure


def box(c, x, y, w, h, brand, name, dose, colour):
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="white", width=1.0)
    c.polygon([(x + w, y), (x + w + 0.35, y + 0.25), (x + w + 0.35, y + h + 0.25), (x + w, y + h)], fill=tint(colour, 0.7), width=0.8)
    c.polygon([(x, y + h), (x + 0.35, y + h + 0.25), (x + w + 0.35, y + h + 0.25), (x + w, y + h)], fill=tint(colour, 0.6), width=0.8)
    c.polygon([(x, y + 1.15), (x + w, y + 1.15), (x + w, y + h), (x, y + h)], fill=tint(colour, 0.86), color=None)
    c.label((x + w / 2, y + (h + 1.15) / 2), rf"\mathrm{{{brand}}}", pos="center", size="LARGE", color=colour)
    c.text((x + 0.25, y + 0.6), STRUT + (name if x > 5 else dose), pos="right", gap=0)
    c.text((x + w - 0.25, y + 0.6), STRUT + (dose if x > 5 else name), pos="left", gap=0)


@figure("f4-13-read-the-package", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Two packages with large brands, Zanzibrin and Okapidol. Under the brand stand in smaller letters paracetamol 500 mg and "
            "acetaminophen 500 mg. Arrows say: the brand of one company, and the public name of the substance.")
def read_the_package(c):
    page(c, FULL, 2.0)
    box(c, 0.2, 0.75, 4.6, 3.0, "Zanzibrin", "paracetamol", "500 mg", PLUS)
    box(c, 8.3, 0.75, 4.6, 3.0, "Okapidol", "acetaminophen", "500 mg", MINUS)
    c.text((6.72, 3.75), STRUT + "the brand", color=COUNT)
    c.text((6.72, 1.95), STRUT + "the public name", color=MARK)
    c.arrow((5.9, 3.55), (4.4, 2.95), color=COUNT, width=1.0)
    c.arrow((7.55, 3.55), (8.75, 2.95), color=COUNT, width=1.0)
    c.arrow((6.3, 1.65), (4.65, 1.45), color=MARK, width=1.0)
    c.arrow((7.1, 1.65), (8.45, 1.45), color=MARK, width=1.0)
    c.text((6.72, 0.3), STRUT + "How much is in one tablet stands beside the public name.", color="mutedtext")
