"""S13, Chapter 3, fig:zed-names-for-a-number. Three atomic numbers and their names in four languages."""

from _s13 import PROTON, page

from chb.figlib import FULL, figure, tint

ROWS = ((11, "Na", "sodium", "Natrium", "sodio", "natri"), (19, "K", "potassium", "Kalium", "potasio", "kali"),
        (82, "Pb", "lead", "Blei", "plomo", "chì"))


@figure("s13-03-names-for-a-number", size=(FULL, 1.85), kind="map",
        alt=("Three rows. 11, Na: sodium in English, Natrium in German, sodio in Spanish, natri in Vietnamese. 19, K: potassium, "
             "Kalium, potasio, kali. 82, Pb: lead, Blei, plomo, chì."))
def names(c):
    page(c, FULL, 1.85)
    cols = (1.6, 4.4, 6.9, 9.2, 11.8)
    for x, words in zip(cols[1:], ("English", "German", "Spanish", "Vietnamese"), strict=True):
        c.text((x, 4.3), words, pos="center", size="footnotesize", color="mutedtext")
    for k, (z, s, *names_) in enumerate(ROWS):
        y = 3.4 - 1.15 * k
        c.rounded_rect(0.4, y - 0.48, 2.8, y + 0.48, 0.1, color=PROTON, width=0.9, fill=tint(PROTON, 0.92))
        c.label((1.05, y), str(z), pos="center", color=PROTON, tick=True)
        c.label((2.1, y), rf"\mathrm{{{s}}}", pos="center")
        for x, name in zip(cols[1:], names_, strict=True):
            c.text((x, y), name, pos="center")
