"""F6, Chapter 7, fig:krl-names-and-later. Six names of the list on a line of time from 1860 to 1872."""

from _f6_07 import FULL, GREY, SOURCE, W, figure, page, say, tint


PEOPLE = (("Stanislao Cannizzaro", ((1861, "Palermo"), (1871, "Rome"))), ("August Kekulé", ((1865, "ring of benzene"), (1867, "Bonn"))),
          ("Lothar Meyer", ((1864, "book on the theories of chemistry"),)), ("Dmitri Mendeleev", ((1869, "table of the elements"),)),
          ("Alexander Borodin", ((1862, "professor"), (1869, "first symphony"))), ("Joseph Henry Gilbert", ((1867, "Royal Medal, with Lawes"),)))


@figure("f6-07-names-and-later", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Six rows on a line of time from 1860 to 1872. Cannizzaro: Palermo 1861, Rome 1871. Kekulé: ring of benzene 1865, Bonn "
            "1867. Meyer: book on the theories 1864. Mendeleev: table of the elements 1869. Borodin: professor 1862, first symphony "
            "1869. Gilbert: Royal Medal with Lawes 1867.")
def names_and_later(c):
    page(c, FULL, 2.75)
    X = lambda t: 4.25 + 0.67 * (t - 1860)
    for t in range(1860, 1873, 2):
        c.segment((X(t), 0.75), (X(t), 6.4), color=tint(GREY, 0.75), width=0.5)
        say(c, X(t), 0.4, str(t), color=GREY)
    c.segment((X(1860), 0.75), (X(1860), 6.4), color=GREY, width=1.8)
    say(c, X(1860), 6.7, "in the hall, September 1860", color=GREY)
    for k, (name, marks) in enumerate(PEOPLE):
        y = 5.75 - 0.92 * k
        say(c, X(1860) - 0.25, y, name.replace("é", "\\'e"), pos="left")
        c.segment((X(1860), y), (X(1872), y), color=tint(SOURCE, 0.45), width=2.6)
        for t, words in marks:
            c.circle((X(t), y), 0.11, n=24, color=SOURCE, fill=SOURCE)
            far = t >= 1871 or words.startswith("ring")
            say(c, X(t) + (0.35 if far else -0.1), y + 0.32, words, pos="left" if far else "right")
    assert W
