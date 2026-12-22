"""F2, Chapter 12, fig:nbk-old-page. A page of a school notebook of 1886."""

from chb.figlib import FULL, figure, photo


@figure("f2-12-old-page", size=(FULL, 3.32), kind="photograph",
        alt="Photograph of a notebook page in pencil with the number 68 at the top and red lines that make three columns. Experiment: rubbing one end with N. Pole and other with "
            "S. Pole, touch it to a bit of iron wire or nail, suspend the needle in a loop of thread, infer the difference between sheet iron and steel. Observation: strongly but does "
            "not pull it up; the needle takes the direction north and south; steel is magnetized better than iron. Conclusion: iron and steel can both be attracted by a magnet; "
            "steel is better for conducting than iron as it will hold the magnetism; needles for compasses are magnetized.")
def old_page(c):
    photo.show(c, photo.read("photos/student-page-1886"), 13.2, at=(0, 0))
