"""S13, Chapter 12, fig:dec-perey. A drawn portrait of Marguerite Perey, and some dates of her life."""

from _s13 import page
from _s13_12 import LIVE

from chb.figlib import FULL, figure, photo

DATES = ((1909, "born near Paris"), (1929, "assistant of Marie Curie, at 19"), (1939, "element 87 is announced"),
         (1946, "doctor of science"), (1949, "professor in Strasbourg"), (1962, "first woman in the Academy"), (1975, "dies of a cancer"))


@figure("s13-12-perey", size=(FULL, 2.7), kind="photograph",
        alt="On the left a drawn portrait of a woman with short dark hair. On the right a line of time from the top to the bottom: "
            "1909 born near Paris, 1929 assistant of Marie Curie at 19, 1939 element 87 is announced, 1946 doctor of science, 1949 "
            "professor in Strasbourg, 1962 first woman in the Academy, 1975 dies of a cancer.")
def perey(c):
    page(c, 5.28, 2.7)
    photo.show(c, photo.read("photos/perey-portrait"), width=4.6, at=(0.3, 6.7), credit=False)
    c.text((0.3, 0.35), "Drawing: Waltercolor, CC BY-SA 4.0", pos="right", size="footnotesize")
    x, top, low = 6.2, 6.4, 1.2

    def y(year):
        return top - (year - 1909) * (top - low) / 66

    c.segment((x, top), (x, low), color="ink", width=1.2)
    at = [y(a) for a, _ in DATES]
    lab = [6.4, 4.9, 4.05, 3.4, 2.9, 2.0, 1.2]
    for (year, words), p, q in zip(DATES, at, lab, strict=True):
        c.circle((x, p), 0.09, color=LIVE, fill=LIVE, width=0.4)
        c.segment((x + 0.12, p), (x + 0.5, q), color="muted", width=0.6)
        c.text((x + 0.55, q), f"{year}  {words}", pos="right", size="footnotesize")
