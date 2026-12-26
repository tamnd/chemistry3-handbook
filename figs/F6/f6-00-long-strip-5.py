"""F6, front matter, fig:f6-long-strip-5. From 1860 to 1900, with the words and the dates of the chapters."""

from _f6_00 import FULL, H, draw, figure

EUROPE = [
    (1861, "1861", "Loschmidt prints his drawings of molecules", 8),
    (1865, "1865", "Kekulé closes the ring of benzene", 8),
    (1868, "1868", "red alizarin without the root", 10),
    (1869, "1869", "Mendeleev prints a table", 9),
    (1874, "1874", "van 't Hoff and Le Bel: four arms in space", 8),
    (1874.1, "1874", "Julia Lermontova is a doctor of chemistry", 8),
    (1875, "1875", "gallium is found", 9),
    (1886, "1886", "Moissan sets fluorine free", 5),
    (1887, "1887", "Arrhenius: salts fall into ions", 11),
    (1897, "1897", "indigo from a works on the Rhine", 10),
    (1898, "1898", "polonium and radium; Crookes warns of a hunger for wheat", 11),
    (1899, "29 July 1899", "The Hague: no shells with gas", 12),
]
OTHERS = [
    (1881, "1879 to 1883", "Chile, Bolivia and Peru fight a war, and after it the saltpetre is Chile's", 12),
    (1889, "1889", "Prafulla Chandra Ray begins to teach in Calcutta", 13),
    (1896, "1896", "Ray describes mercurous nitrite, a salt that nobody had made", 13),
]


@figure("f6-00-long-strip-5", size=(FULL, H), aspect="auto", kind="story",
        alt=("A time line that runs down, from 1860 to 1900, with Europe on the left and other places on the right. Left: 1861, 1865, "
             "1868, 1869, 1874, 1874, 1875, 1886, 1887, 1897, 1898, 29 July 1899. Right: 1879 to 1883, 1889, 1896."))
def strip(c):
    draw(c, 1860, 1900, (1860, 1870, 1880, 1890, 1900), EUROPE, OTHERS)
