"""A2, Chapter 4, fig:frg-beside-oxygen. The break beside a carbon atom with oxygen, for an alcohol and a ketone, with half arrows."""

from _a2_04 import FULL, ION, LOST, figure, molecules, page, words


@figure("a2-04-beside-oxygen", size=(FULL, 3.4), aspect="auto", kind="mechanism",
        alt="Two rows. Above, the ion of butan-2-ol: three half arrows make a second bond between carbon and oxygen and break the bond to the "
            "ethyl group. The ion at 45 stays, and an ethyl radical, 29, leaves. Below, the ion of pentan-3-one: in the same way the ion at "
            "57 with three bonds between carbon and oxygen stays, and an ethyl radical, 29, leaves.")
def beside(c):
    page(c, FULL, 3.4)
    for name, y, whole, stays in (("butan-2-ol-ion-loses-ethyl", 6.0, 74, 45), ("pentan-3-one-ion-loses-ethyl", 1.75, 86, 57)):
        m = molecules.mechanism(f"mechanisms/{name}.yaml")
        a = molecules.state(c, m, 1, (0.75, y), 1.15 if stays == 45 else 1.05, letters="all")
        molecules.reaction_arrow(c, (5.75 if stays == 57 else 5.3, y), "->", 0.9)
        b = molecules.state(c, m, 2, (7.4 if stays == 45 else 7.55, y), 1.15 if stays == 45 else 1.05, letters="all")
        words(c, (a.box[0] + a.box[2]) / 2, y - 0.95, f"{whole}")
        k = 3 if stays == 45 else 4                                     # the first atom of the group that leaves
        words(c, (b.box[0] + b.at[k - 2][0] + 0.3) / 2, y - 0.95, f"{stays}, seen", colour=ION)
        words(c, (b.at[k - 1][0] + b.box[2]) / 2, y - 0.95, "29, leaves", colour=LOST)
    c.segment((0.2, 4.0), (13.2, 4.0), color="light", width=0.6)
