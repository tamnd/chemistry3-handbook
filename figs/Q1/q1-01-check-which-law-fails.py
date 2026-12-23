"""Q1, Chapter 1, fig:col-check-which-law. Three people give a reason why an atom lasts. The second one is wrong."""

from _q1 import KINETIC, PLUS, POTENTIAL, STRUT, page, tint

from chb.figlib import FULL, figure

SAY = (("A", PLUS, ("It has no path, so it is", "no charge that swings", "to and fro.")),
       ("B", KINETIC, ("It runs so fast that the", "light has no time", "to leave.")),
       ("C", POTENTIAL, ("A smaller room costs", "more energy of motion", "than the pull can pay.")))


@figure("q1-01-check-which-law-fails", size=(FULL, 2.0), kind="story", aspect="auto",
        alt="Three people with speech bubbles. A says: it has no path, so it is no charge that swings to and fro. B says: it runs so fast "
            "that the light has no time to leave. C says: a smaller room costs more energy of motion than the pull can pay.")
def which(c):
    page(c, FULL, 2.0)
    for k, (name, colour, words) in enumerate(SAY):
        x = 0.1 + 4.5 * k
        c.rounded_rect(x, 2.35, x + 4.2, 4.95, 0.25, color=colour, width=1.1, fill=tint(colour, 0.92))
        c.polygon([(x + 1.75, 2.37), (x + 2.3, 2.37), (x + 2.05, 1.85)], fill=tint(colour, 0.92), color=None)
        c.path([(x + 1.75, 2.35), (x + 2.05, 1.85), (x + 2.3, 2.35)], color=colour, width=1.1)
        for j, w in enumerate(words):
            c.text((x + 2.1, 4.35 - 0.7 * j), STRUT + w, pos="center")
        c.circle((x + 2.05, 1.3), 0.33, color=colour, width=1.2, fill="white")
        c.path([(x + 1.35, 0.1), (x + 1.5, 0.65), (x + 2.05, 0.85), (x + 2.6, 0.65), (x + 2.75, 0.1)], color=colour, width=1.2,
               fill=tint(colour, 0.6))
        c.text((x + 2.05, 0.4), name, pos="center", color="ink")
