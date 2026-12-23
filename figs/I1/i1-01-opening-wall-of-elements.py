"""I1, Chapter 1, fig:trd-opening-wall. Photographs of the elements of the groups 13 to 16."""

from chb.figlib import FULL, figure, photo

from _i1_01 import page, rect, words

COLOURS = "real"   # the photographs keep their colours in the dark mode of the site

PICTURES = {"B": "photos/boron-pieces", "C": "photos/graphite-mineral", "Al": "photos/aluminium-piece", "Si": "photos/silicon-piece",
            "P": "photos/phosphorus-red", "S": "photos/sulfur-pieces", "Ga": "photos/gallium-crystals", "Ge": "photos/germanium-piece",
            "As": "photos/arsenic-ampoule", "Se": "photos/selenium-three", "In": "photos/indium-bars", "Sn": "photos/tin-blob",
            "Sb": "photos/antimony-piece", "Te": "photos/tellurium-disc", "Tl": "photos/thallium-ampoule", "Pb": "photos/lead-bead",
            "Bi": "photos/bismuth-crystal"}
WALL = ("B C N O", "Al Si P S", "Ga Ge As Se", "In Sn Sb Te", "Tl Pb Bi Po")


@figure("i1-01-opening-wall-of-elements", size=(FULL, 3.6), kind="photograph",
        alt="A wall of photographs in four columns, groups 13 to 16, and five rows, 2 to 6. At the top black boron and grey graphite, then silvery "
            "aluminium, shiny silicon, red phosphorus, yellow sulfur; below them grey pieces, most of them bright metals. The squares of nitrogen, oxygen "
            "and polonium are empty.")
def wall(c):
    page(c, FULL, 3.6)
    w, h, dx, dy = 2.4, 1.6, 3.22, 1.7
    top = 8.62
    for i in range(4):
        words(c, 0.55 + dx * i + w / 2, top + 0.28, str(13 + i), color="mutedtext")
    for j, line in enumerate(WALL):
        y = top - dy * j
        words(c, 0.25, y - h / 2, str(j + 2), color="mutedtext")
        for i, s in enumerate(line.split()):
            x = 0.55 + dx * i
            if s in PICTURES:
                shot = photo.read(PICTURES[s])
                wide = min(w, h * shot.width / shot.height)
                photo.show(c, shot, wide, at=(x + (w - wide) / 2, y), bar=False, credit=False)
            else:
                rect(c, x, y - h, x + w, y, fill="#F4F6F8", color="muted", width=0.6)
            c.label((x + w + 0.05, y - h / 2), rf"\mathrm{{{s}}}", pos="right", gap=2)
