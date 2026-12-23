"""O1, Chapter 12, fig:rad-pills. Three rows: what was tested, on how many people, and what was found (nccih2023)."""

from _o1_12 import RIGHT, WARM, WRONG, page, tint, words

from chb.figlib import FULL, figure

H = 2.7


def pill(c, x, y, colour):
    c.rounded_rect(x - 0.6, y - 0.24, x + 0.6, y + 0.24, 0.23, fill=tint(colour, 0.75), color="ink", width=0.8)
    c.rounded_rect(x - 0.6, y - 0.24, x + 0.05, y + 0.24, 0.23, fill=tint(colour, 0.2), color="ink", width=0.8)


def fruit(c, x, y):
    c.circle((x - 0.3, y), 0.3, fill=tint(WRONG, 0.35), color="ink", width=0.8)
    c.path([(x - 0.3, y + 0.28), (x - 0.22, y + 0.5)], color="ink", width=1.2)
    c.polygon([(x + 0.12, y - 0.32), (x + 0.42, y + 0.28), (x + 0.68, y + 0.16)], fill=tint(WARM, 0.2), color="ink", width=0.8)
    for dx in (0.45, 0.6, 0.75):
        c.path([(x + 0.55, y + 0.22), (x + dx, y + 0.5)], color=RIGHT, width=1.2)


@figure("o1-12-more-is-not-better", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows. Pills with beta-carotene, more than 90,000 people: more lung cancer in smokers. Pills with vitamin E, 5 studies with "
            "76,777 people: no fewer cancers. Much fruit and vegetables, 95 studies with more than 2 million people: less heart disease and cancer, "
            "but people were only watched, so the cause is open.")
def pills(c):
    page(c, FULL, H)
    for x, t in ((2.5, "what"), (6.0, "how many people"), (9.2, "what was found")):
        words(c, x, 6.35, t, "mutedtext", pos="right")
    rows = [(5.2, "beta-carotene", "pills", "more than 90,000", "tested", "more lung cancer", "among smokers", WRONG, lambda x, y: pill(c, x, y, WARM)),
            (3.2, "vitamin E", "pills", "76,777", "tested in 5 studies", "not fewer cancers", "", "ink", lambda x, y: pill(c, x, y, "#CA8A04")),
            (1.2, "much fruit and", "vegetables", "more than 2 million", "asked, 95 studies", "fewer ill people, but", "the cause is open", RIGHT,
             lambda x, y: fruit(c, x, y))]
    for y, a, b, n, how, r, s, colour, icon in rows:
        icon(1.25, y)
        for x, t, u, ink, soft in ((2.5, a, b, "ink", "ink"), (6.0, n, how, "ink", "mutedtext"), (9.2, r, s, colour, colour)):
            words(c, x, y + (0.25 if u else 0), t, ink, pos="right")
            if u:
                words(c, x, y - 0.25, u, soft, pos="right")
        if y > 2:
            c.segment((0.3, y - 1.0), (13.1, y - 1.0), color="light", width=0.8)
