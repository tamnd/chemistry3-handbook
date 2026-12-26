"""F6, Chapter 4, fig:phg-two-camps. Who stood where in 1780, 1785, 1790 and 1796. Only names for which a source of the chapter tells it."""

from _f6_04 import FULL, GREY, INK, OXYGEN, PRIESTLEY, SOURCE, TODAY, W, box, figure, page, say, tint

WHERE = {1780: (("Guyton", "Priestley", "Macquer"), (), ("Lavoisier",)),
         1785: (("Guyton", "Priestley", "Berthollet"), (), ("Lavoisier",)),
         1790: (("Kirwan", "Priestley"), (), ("Guyton", "Lavoisier", "Paulze", "Berthollet")),
         1796: (("Priestley",), ("Fulhame",), ("Kirwan", "Guyton"))}


@figure("f6-04-two-camps", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A table with four years and three bands. With phlogiston: 1780 Priestley, Guyton, Macquer; 1785 Priestley, Guyton, "
            "Berthollet; 1790 Priestley, Kirwan; 1796 Priestley. With neither: 1796 Fulhame. With oxygen: 1780 Lavoisier; 1785 "
            "Lavoisier; 1790 Lavoisier, Paulze Lavoisier, Guyton, Berthollet; 1796 Guyton, Berthollet, Kirwan.")
def two_camps(c):
    page(c, FULL, 3.0)
    bands = ((4.55, 6.75, ["with", "phlogiston"], GREY), (3.45, 4.45, ["with neither"], TODAY), (0.15, 3.35, ["with", "oxygen"], OXYGEN))
    for low, high, words, colour in bands:
        box(c, 0.1, low, W - 0.1, high, tint(colour, 0.92), None)
        say(c, 0.25, (low + high) / 2 + 0.23 * (len(words) - 1), [rf"\textbf{{{w}}}" for w in words], pos="right", color=colour, lead=0.46)
    xs = {1780: 3.75, 1785: 6.3, 1790: 8.85, 1796: 11.6}
    for year, x in xs.items():
        say(c, x, 7.2, rf"\textbf{{{year}}}", size="normalsize")
    put, last = {}, {}
    for year, side in WHERE.items():
        for (low, high, _, _), names in zip(bands, side, strict=True):
            for k, name in enumerate(names):
                y = high - 0.42 - 0.66 * k if len(names) > 1 or high - low > 1.2 else (low + high) / 2
                put[name, year] = y
    for (name, year), y in put.items():
        if name in ("Guyton", "Kirwan"):
            colour = SOURCE if name == "Guyton" else PRIESTLEY
            if name in last:
                a, b = last[name]
                c.segment((xs[a] + 0.8, b), (xs[year] - 0.8, y), color=colour, width=1.5)
            last[name] = (year, y)
    for (name, year), y in put.items():
        colour = {"Guyton": SOURCE, "Kirwan": PRIESTLEY, "Fulhame": TODAY}.get(name, INK)
        say(c, xs[year], y, rf"\textbf{{{name}}}" if colour != INK else name, color=colour)
