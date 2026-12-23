"""E1, Chapter 8, fig:lau-jobs. The fifteen names of the box in five groups, one for each job."""

from _e1 import page, tint
from _e1_08 import HEAPS, JOBS, STRUT, job

from chb.figlib import FILL, FULL, figure


@figure("e1-08-five-jobs", size=(FULL, 1.6), kind="drawing",
        alt="Five columns. 1 loosen fat: soap, anionic and non-ionic surfactant. 2 clear the water: washing soda, zeolite, citrate, polycarboxylate. "
            "3 cut: protease, amylase, lipase, cellulase. 4 take the colour: percarbonate, helper. 5 change the look: brightener, perfume.")
def jobs(c):
    page(c, FULL, 1.6)
    w = 2.62
    for k, (name, colour) in JOBS.items():
        x = 0.08 + (w + 0.05) * (k - 1)
        c.rounded_rect(x, 0.1, x + w, 3.97, 0.1, color=colour, width=0.9, fill="white", layer=FILL)
        c.rounded_rect(x, 2.97, x + w, 3.97, 0.1, color=colour, width=0.9, fill=tint(colour, 0.85), layer=FILL)
        job(c, (x + 0.3, 3.47), k)
        words = name.split(" ")
        lines = [name] if len(words) == 1 else [words[0], " ".join(words[1:])]
        for j, t in enumerate(lines):
            c.text((x + 0.6, 3.47 + 0.21 * (len(lines) - 1) - 0.42 * j), STRUT + t, pos="right", gap=0)
        y = 2.6
        for n, g in HEAPS:
            if g == k:
                for t in [n.replace("-|", "")] if "-|" in n else n.split("|"):
                    c.text((x + 0.2, y), STRUT + t, pos="right", gap=0)
                    y -= 0.42
                y -= 0.14
