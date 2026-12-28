"""P10, Chapter 14: the field with two springs, three views, the short road, the three roads, field and forest, the house, and the cloud with one name."""

# names
from _p10_fal import (
    BACK, CAESIUM, FILL, FULL, GREEN, GREY, IODINE, LINE, MAIN, MARK, NEW, SKY, SOIL, STRONTIUM, TESTS, arrow, cloud, cow, cross, figure, grass, ion, mushroom, page, panel, random, rain, rect, says,
    shape, soft, tint, tree, words,
)
# end


def earth(c, x0, x1, y0, y1, share=0.6):
    rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(SOIL, share), layer=BACK)
    c.segment((x0, y1), (x1, y1), color=GREEN, width=2.0, layer=FILL)


def band(c, x0, x1, y0, y1, colour, n, seed):
    r = random.Random(seed)
    for _ in range(n):
        c.circle((r.uniform(x0, x1), min(max(r.gauss((y0 + y1) / 2, (y1 - y0) / 5), y0), y1)), 0.045, fill=colour, color=colour, width=0.3, layer=MAIN)


@figure("p10-14-opening-two-springs", size=(FULL, 3.1), kind="drawing",
        alt="A meadow with a cow under a pale cloud, and below it the soil cut open. In the upper soil lie two bands of small dots that overlap: grey ones, marked 1963, a little deeper, and red ones, marked 1986, above them.")
def opening(c):
    page(c, FULL, 3.1)
    earth(c, 0.3, 13.4, 0.5, 4.3)
    grass(c, 0.4, 13.3, 4.3)
    cow(c, 5.0, 4.3, 1.25)
    cow(c, 9.6, 4.3, 0.95, colour="#78716C")
    cloud(c, 11.6, 6.9, 0.9)
    cloud(c, 2.0, 7.0, 0.7)
    band(c, 0.6, 10.2, 2.2, 3.8, TESTS, 190, 1963)
    band(c, 0.6, 10.2, 3.1, 4.1, NEW, 240, 1986)
    words(c, 10.5, 3.62, [r"\textbf{spring of 1986}"], pos="right", colour=NEW)
    words(c, 10.5, 2.85, [r"\textbf{spring of 1963}"], pos="right", colour=TESTS)
    words(c, 0.6, 1.0, "below: the soil of before", pos="right")
    says(c, 13.3, 0.2, "drawn, the marks are ours")


@figure("p10-14-three-views-a-deposit", size=(FULL, 3.1), kind="drawing",
        alt="Three cards. Left: a core of soil with dark dots near its top, on a scale in centimetres. Middle: two layers of clay drawn as grey bars, between them a caesium ion and potassium ions. Right: a balance as bars: what fell 100, what has decayed 61, what is left after 40.7 years 39.")
def views(c):
    page(c, FULL, 3.1)
    for x, t in ((0.3, "what one can take"), (4.75, "what one thinks of"), (9.2, "what one writes")):
        panel(c, x, 0.6, x + 4.2, 7.5, r"\textbf{" + t + "}")
    # the core
    rect(c, 1.5, 1.3, 2.7, 6.2, colour=LINE, width=1.4, fill=tint(SOIL, 0.55), layer=FILL)
    r = random.Random(3)
    for _ in range(90):
        c.circle((r.uniform(1.6, 2.6), 6.1 - min(abs(r.gauss(0.5, 0.75)), 4.4)), 0.045, fill=CAESIUM, color=CAESIUM, width=0.3, layer=MAIN)
    for k in range(4):
        y = 6.2 - 4.9 * k / 3
        c.segment((2.7, y), (2.82, y), color=LINE, width=0.9)
        words(c, 2.95, y, f"{10 * k} cm", pos="right")
    words(c, 2.4, 0.92, "a core of soil", colour="mutedtext")
    # the clay
    for y in (2.0, 4.9):
        rect(c, 5.05, y, 8.65, y + 0.75, colour=GREY, width=1.1, fill=tint(GREY, 0.7), layer=FILL)
        words(c, 6.85, y + 0.375, "layer of clay")
    ion(c, 6.0, 3.82, 0.62, "K$^{+}$", "#0F766E")
    ion(c, 7.7, 3.82, 0.75, "Cs$^{+}$", CAESIUM)
    words(c, 6.85, 0.92, "a place between layers", colour="mutedtext")
    # the balance
    for k, (t, v, colour) in enumerate((("fell in 1986", 100, NEW), ("decayed", 61, GREY), ("left in 2026", 39, CAESIUM))):
        y = 5.75 - 1.6 * k
        words(c, 9.5, y + 0.5, t, pos="right")
        rect(c, 9.5, y - 0.25, 9.5 + 0.029 * v, y + 0.25, colour=colour, width=1.0, fill=tint(colour, 0.5), layer=FILL)
        words(c, 9.62 + 0.029 * v, y, str(v), pos="right")
    words(c, 11.3, 0.92, "caesium-137, in percent", colour="mutedtext")
    says(c, 13.4, 0.25, "drawn")


@figure("p10-14-grass-cow-milk", size=(FULL, 2.7), kind="drawing",
        alt="From left to right: a cloud with rain over a wide meadow, a cow that grazes, a milk can, and a throat with the thyroid marked. Arrows join them. Under the meadow: many square metres. Under the can: a few litres. Under the throat: one small gland.")
def road(c):
    page(c, FULL, 2.7)
    earth(c, 0.3, 7.4, 1.3, 1.75, 0.5)
    grass(c, 0.4, 7.3, 1.75, h=0.26)
    cloud(c, 1.9, 5.6, 0.85)
    rain(c, 0.8, 3.0, 3.0, 5.1, IODINE, 16, 5)
    cow(c, 5.6, 1.75, 1.2)
    arrow(c, 7.3, 2.6, 8.2, 2.6, IODINE)
    shape(c, [(8.6, 1.5), (8.5, 3.0), (8.85, 3.5), (8.85, 4.0), (9.65, 4.0), (9.65, 3.5), (10.0, 3.0), (9.9, 1.5)], "#64748B", 0.75)
    words(c, 9.25, 2.4, "milk")
    arrow(c, 10.3, 2.6, 11.1, 2.6, IODINE)
    # the throat
    c.path(soft([(11.5, 1.4), (11.75, 2.1), (11.75, 3.3), (11.5, 3.9), (11.7, 4.9), (12.3, 5.2), (12.9, 4.9), (13.1, 3.9), (12.85, 3.3), (12.85, 2.1), (13.1, 1.4)]), color=LINE, width=1.5, layer=MAIN)
    for s in (-1, 1):
        shape(c, [(12.3 + 0.03 * s, 2.45), (12.3 + 0.12 * s, 2.7), (12.3 + 0.22 * s, 3.15), (12.3 + 0.38 * s, 2.9), (12.3 + 0.3 * s, 2.35)], IODINE, 0.3, layer=MARK)
    words(c, 12.3, 1.75, "thyroid")
    words(c, 3.8, 0.8, "many square metres", colour="mutedtext")
    words(c, 9.25, 0.8, "a few litres", colour="mutedtext")
    words(c, 12.2, 0.8, "one small gland", colour="mutedtext")
    words(c, 3.4, 4.2, "iodine-131", pos="right", colour=IODINE)
    says(c, 13.4, 0.2, "drawn")


@figure("p10-14-three-elements-three-roads", size=(FULL, 3.5), kind="drawing",
        alt="Three rows under one cloud. Iodine: grass, milk, thyroid; half of it is gone after 8 days. Caesium: soil and clay, plants, muscle; half after 30 years. Strontium: soil, milk, bone; half after 29 years.")
def roads(c):
    page(c, FULL, 3.5)
    cloud(c, 1.75, 7.9, 0.75)
    words(c, 1.75, 7.9, "one rain")
    rows = ((IODINE, "iodine-131", ("grass", "milk", "thyroid"), "8 days", "with chlorine"), (CAESIUM, "caesium-137", ("clay, roots", "food", "muscle"), "30 years", "with potassium"),
            (STRONTIUM, "strontium-90", ("soil, roots", "milk", "bone"), "29 years", "with calcium"))
    words(c, 6.9, 7.95, r"\textbf{road}")
    words(c, 12.25, 7.95, r"\textbf{half-life}")
    for k, (colour, name, stops, time, with_) in enumerate(rows):
        y = 6.35 - 2.15 * k
        rect(c, 0.3, y - 0.75, 3.2, y + 0.75, colour=colour, width=1.2, fill=tint(colour, 0.8), layer=FILL)
        words(c, 1.75, y, [r"\textbf{" + name + "}", with_])
        for j, t in enumerate(stops):
            x = 4.95 + 2.45 * j
            arrow(c, x - 1.6 if j else 3.25, y, x - 0.9, y, colour)
            c.rounded_rect(x - 0.86, y - 0.42, x + 0.82, y + 0.42, 0.12, color=GREY, width=0.9, fill="#ffffff", layer=FILL)
            words(c, x, y, t)
        words(c, 12.25, y, time)
    c.segment((11.15, 0.9), (11.15, 7.4), color="light", width=1.0, layer=BACK)
    says(c, 13.4, 0.35, "drawn, not a map")


@figure("p10-14-mushroom-and-moor", size=(FULL, 3.0), kind="drawing",
        alt="Left: a field of grain over soil with clay; an arrow leads caesium down into the clay, and there it ends. Right: a forest with a mushroom over a dark layer of leaves; arrows go in a circle from the litter to the mushroom and the tree and back with the falling leaves.")
def forest(c):
    page(c, FULL, 3.0)
    for x0, x1, t in ((0.3, 6.6, "field with clay"), (7.1, 13.4, "forest floor, little clay")):
        panel(c, x0, 0.65, x1, 7.3, r"\textbf{" + t + "}")
    rect(c, 0.45, 0.8, 6.45, 3.4, colour=None, width=0, fill=tint(SOIL, 0.6), layer=BACK)
    c.segment((0.45, 3.4), (6.45, 3.4), color=GREEN, width=1.8, layer=FILL)
    for k in range(9):
        x = 0.9 + 0.62 * k
        c.segment((x, 3.4), (x, 4.6), color="#A16207", width=1.3, layer=FILL)
        shape(c, [(x - 0.09, 4.5), (x, 5.1), (x + 0.09, 4.5)], "#A16207", 0.4, width=0.8)
    for y in (1.05, 1.35, 1.65):
        rect(c, 1.0, y, 4.0, y + 0.14, colour=GREY, width=0.7, fill=tint(GREY, 0.5), layer=FILL)
    arrow(c, 2.5, 3.2, 2.5, 1.95, CAESIUM)
    words(c, 2.75, 2.65, "nearly all", pos="right", colour=CAESIUM)
    c.path([(4.93, 2.4), (4.93, 3.9)], arrow="->", color=CAESIUM, width=0.9, layer=MARK)
    words(c, 5.08, 2.65, "a little", pos="right", colour=CAESIUM)
    words(c, 4.2, 1.42, "clay: a trap", pos="right")
    rect(c, 7.25, 0.8, 13.25, 2.2, colour=None, width=0, fill=tint(SOIL, 0.7), layer=BACK)
    rect(c, 7.25, 2.2, 13.25, 3.0, colour=None, width=0, fill=tint("#44403C", 0.45), layer=BACK)
    words(c, 10.25, 2.6, "leaves, needles, threads of fungi")
    tree(c, 8.4, 3.0, 3.4)
    mushroom(c, 11.7, 3.0, 0.95)
    c.path(soft([(9.0, 3.15), (9.35, 4.0), (9.3, 5.2)]), arrow="->", color=CAESIUM, width=1.8, layer=MARK)
    c.path(soft([(9.8, 5.4), (10.5, 5.3), (10.7, 4.2), (10.6, 3.15)]), arrow="->", color=CAESIUM, width=1.8, layer=MARK)
    c.path(soft([(12.3, 3.12), (12.75, 3.6), (12.3, 4.15)]), arrow="->", color=CAESIUM, width=1.8, layer=MARK)
    words(c, 11.0, 5.75, "falls and rots", colour=CAESIUM)
    words(c, 10.25, 1.45, "a circle: nothing holds it")
    says(c, 13.4, 0.28, "drawn")


@figure("p10-14-moving-away-has-a-price", size=(FULL, 2.7), kind="drawing",
        alt="A plain house at dusk with dark windows and a closed door. Around it stand words: home, work, neighbours, school friends, care for the old, sleep, a good name.")
def moving(c):
    page(c, FULL, 2.7)
    c.segment((0.4, 1.0), (13.3, 1.0), color=GREY, width=1.6, layer=FILL)
    wall = "#78716C"
    rect(c, 4.9, 1.0, 8.8, 3.9, colour=wall, width=1.4, fill=tint(wall, 0.78), layer=FILL)
    c.path([(4.5, 3.9), (6.85, 5.9), (9.2, 3.9)], closed=True, color=wall, width=1.4, fill=tint(wall, 0.5), layer=FILL)
    for x in (5.35, 7.5):
        rect(c, x, 2.4, x + 0.85, 3.3, colour=LINE, width=1.1, fill="#475569", layer=MAIN)
    rect(c, 6.45, 1.0, 7.25, 2.7, colour=LINE, width=1.1, fill=tint(wall, 0.35), layer=MAIN)
    for x, y, t in ((2.3, 5.3, "home"), (11.4, 5.3, "work"), (1.9, 3.9, "neighbours"), (11.8, 3.9, "school friends"), (2.3, 2.5, "care for the old"), (11.5, 2.5, "sleep"), (6.85, 0.5, "a good name")):
        words(c, x, y, r"\textbf{" + t + "}" if t in ("home", "work", "a good name") else t)
    says(c, 13.4, 0.2, "drawn, no real house")


@figure("p10-14-error-one-stuff", size=(FULL, 2.6), kind="drawing",
        alt="Left: a cloud with the words the radioactivity, crossed out. Right: a cloud with four names and their half-lives: xenon-133, 5 days; iodine-131, 8 days; caesium-137, 30 years; strontium-90, 29 years.")
def error(c):
    page(c, FULL, 2.6)
    cloud(c, 3.0, 3.6, 1.75, colour="#65A30D", share=0.75)
    words(c, 3.0, 3.75, "``the radioactivity''")
    cross(c, 3.0, 3.6, 1.1)
    words(c, 3.0, 1.6, "one word, no element", colour="mutedtext")
    cloud(c, 9.9, 3.6, 2.35, colour=SKY, share=0.82)
    for x, y, t, d, colour in ((9.0, 4.05, "xenon-133", "5 days", GREY), (11.0, 4.05, "iodine-131", "8 days", IODINE), (8.7, 3.1, "caesium-137", "30 years", CAESIUM), (11.15, 3.1, "strontium-90", "29 years", STRONTIUM)):
        words(c, x, y, [r"\textbf{" + t + "}", d], colour=colour)
    words(c, 9.9, 1.6, "each with its name, its time and its road", colour="mutedtext")
    says(c, 13.4, 0.4, "drawn")
