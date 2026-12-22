"""F4, Chapter 13, fig:wor-cut. Two names of medicines cut out of one chemical name. The program checks the letters."""

from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

LONG = "para-acetylaminophenol"
# which letters stay: (first letter from 0, how many)
CUTS = (("paracetamol", ((0, 3), (5, 4), (11, 2), (20, 2)), MARK), ("acetaminophen", ((5, 4), (11, 4), (15, 1), (16, 4)), COUNT))
for name, parts, _ in CUTS:
    assert "".join(LONG[a:a + n] for a, n in parts) == name, name


@figure("f4-13-paracetamol-cut-two-ways", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="The word para-acetylaminophenol twice, letter by letter. In the first row the letters par, acet, am and ol are marked, and "
            "they make paracetamol. In the second row acet, amino and phen are marked, and they make acetaminophen.")
def paracetamol_cut_two_ways(c):
    page(c, FULL, 2.2)
    w = 0.42
    for k, (name, parts, colour) in enumerate(CUTS):
        y = 4.2 - 2.5 * k
        kept = {i for a, n in parts for i in range(a, a + n)}
        for a, n in parts:
            c.polygon([(0.2 + a * w, y - 0.36), (0.2 + (a + n) * w, y - 0.36), (0.2 + (a + n) * w, y + 0.36), (0.2 + a * w, y + 0.36)],
                      fill=tint(colour, 0.8), color=colour, width=0.8)
            c.arrow((0.2 + (a + n / 2) * w, y - 0.42), (0.2 + (a + n / 2) * w, y - 0.8), color=colour, width=0.9)
            c.text((0.2 + (a + n / 2) * w, y - 1.08), STRUT + LONG[a:a + n], color=colour)
        for i, letter in enumerate(LONG):
            c.text((0.2 + (i + 0.5) * w, y), STRUT + letter, color="ink" if i in kept else "muted")
        c.text((0.2 + 22 * w + 0.35, y), STRUT + r"\textbf{" + name + "}", pos="right", gap=0, color=colour)
