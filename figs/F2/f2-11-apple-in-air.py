"""F2, Chapter 11, fig:air-apple. One cut apple after 0, 7 and 31 minutes, from a film with one picture in each minute."""

from chb.figlib import FULL, figure, photo


@figure("f2-11-apple-in-air", size=(FULL, 1.95), kind="photograph",
        alt="Three photographs of the same half of an apple. In the first the flesh is pale green and yellow. After seven minutes yellow and brown patches lie on it. After thirty-one "
            "minutes nearly the whole flesh is darker, and the patches have joined.")
def apple(c):
    c.view(0, 13.4, 0, 4.95)
    pictures = (photo.read("photos/apple-browning-0"), photo.read("photos/apple-browning-7"), photo.read("photos/apple-browning-31"))
    for i, (img, words) in enumerate(zip(pictures, ("the first picture", "7 minutes later", "31 minutes later"), strict=True)):
        x = 4.55 * i
        photo.show(c, img, 4.3, at=(x, 4.95), credit=False)
        c.text((x + 2.15, 1.05), r"\strut " + words, gap=0)
    c.text((0, 0.3), "Photographs: Vassia Atanassova (Spiritia), CC BY-SA 4.0, with words CC BY-SA 4.0", pos="right", gap=0, size="small", color="mutedtext")
