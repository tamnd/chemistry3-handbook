"""P5, Chapter 12, fig:ftr-summary-map. Four stations from the mirror to the spectrum."""

from _p5_10 import FULL, GREY, W, bold, figure, page, say, says
from _p5_ideas import box, link

H = 3.2
STATIONS = (("way", "#0F766E", ["a mirror moves", "and makes one half", "of the light late"], "how far?", ["sets how near two", "lines may be"]),
            ("wave", "#1D4ED8", ["each colour", "gets brighter", "and darker"], "how often to read?", ["sets the bluest", "colour that is safe"]),
            ("sum", "#B45309", ["times a trial wave,", "add up, once for", "each colour"], "hard or soft end?", ["thin with ears, or", "wide and calm"]),
            ("ratio", "#6D28D9", ["with the sample", "over the", "empty beam"], "how many scans?", ["four times as many:", "half the noise"]))


@figure("p5-12-summary-map", size=(FULL, H), kind="map",
        alt="Four boxes in a row, joined by arrows: way, wave, sum, ratio. Below each one stand what happens there, the question that you decide, and what your choice does.")
def draw(c):
    page(c, FULL, H)
    step, old = (W - 0.3) / 4, None
    for k, (name, ink, what, ask, does) in enumerate(STATIONS):
        x = 0.15 + step * (k + 0.5)
        b = box(c, x, 7.2, 1.9, 0.85, bold(name), ink, strong=True)
        if old:
            link(c, old, b)
        old = b
        say(c, x, 6.2, what)
        c.segment((x - 1.4, 4.75), (x + 1.4, 4.75), color=GREY, width=0.6)
        say(c, x, 4.3, "you choose:", color=GREY)
        say(c, x, 3.75, ask, color=ink)
        c.arrow((x, 3.4), (x, 2.75), color=ink, width=1.2)
        say(c, x, 2.35, does)
    say(c, 0.4, 1.0, "Out comes the spectrum: absorbance against wavenumber.", pos="right")
    says(c, W - 0.3, 0.4, "drawn")
