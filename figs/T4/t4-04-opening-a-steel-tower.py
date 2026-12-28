"""T4, Chapter 4, opening. A converter of Oppau hangs from a crane, and beside it stands what goes on inside."""

from _t4_04 import FAR, FAST, FULL, ROOT, figure, page, pt, words

from chb.figlib import photo

H = 3.55


@figure("t4-04-opening-a-steel-tower", size=(FULL, H), kind="photograph",
        alt="An old photograph of a works hall. A steel column, many times as tall as a man and as thick as a thick tree, hangs upright from a crane. Its lid has a ring of heavy bolts. A small man stands on the floor beside its foot. To the right of the photograph a nitrogen molecule and three hydrogen molecules become two molecules of ammonia, with the words: cold is better, hot is faster.")
def way(c):
    page(c, FULL, H)
    photo.show(c, photo.read(ROOT + "/photos/ammonia-converter-oppau"), 5.5, at=(0.2, 8.9), bar=False, credit=True)
    x = 9.7
    words(c, x, 8.6, "In it goes")
    pt.molecule(c, (x - 1.75, 7.6), "N2", r=0.32, turn=20)
    for dx, t in ((-0.45, 60), (0.7, -20), (1.8, 80)):
        pt.molecule(c, (x + dx, 7.6), "H2", r=0.32, turn=t)
    c.arrow((x, 6.8), (x, 5.8), width=1.4)
    words(c, x, 5.3, "Out it comes")
    for dx, t in ((-0.9, 15), (0.9, 70)):
        pt.molecule(c, (x + dx, 4.2), "NH3", r=0.32, turn=t)
    words(c, x, 2.7, "Cold gives more of it.", colour=FAR)
    words(c, x, 2.1, "Heat gives it sooner.", colour=FAST)
    words(c, x, 1.2, "How hot is right?")
