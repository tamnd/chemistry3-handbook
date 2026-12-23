"""S13, Chapter 10, fig:tre-three-questions-again. One outer electron, the nucleus, and what stands between: three questions."""

from _s13 import ELECTRON, PROTON, electron, page
from _s13_10 import CLOUD

from chb.figlib import FULL, figure, tint


@figure("s13-10-three-questions-again", size=(FULL, 1.95), kind="drawing",
        alt="A nucleus on the left, a pale band with electrons in the middle and one electron on the right. Question 1 points at the nucleus: "
            "how large is the plus? Question 2 is a double arrow from the nucleus to the electron: how far away? Question 3 points at the "
            "band: how many electrons stand between?")
def three(c):
    page(c, FULL, 1.95)
    y = 2.55
    c.rounded_rect(5.2, y - 0.8, 7.2, y + 0.8, 0.2, color="muted", fill=tint(CLOUD, 0.75), width=0.5)
    for i in range(10):
        electron(c, 5.65 + 0.54 * (i % 3) + (0.27 if i // 3 % 2 else 0) + (0.27 if i == 9 else 0) - (0.13 if i < 9 else 0), y + 0.55 - 0.36 * (i // 3), 0.12)
    c.circle((2.2, y), 0.62, fill=PROTON, color="white", width=0.5)
    c.text((2.2, y), "+", color="white", size="Large")
    electron(c, 11.2, y, 0.2)
    c.arrow((10.8, y), (9.2, y), color=PROTON, width=1.6)
    c.text((8.3, y), "pull", color=PROTON, pos="center")
    c.text((2.2, 4.2), "1. How large is the plus?", color=PROTON)
    c.text((8.3, 4.2), "3. How many electrons stand between?", pos="center")
    c.segment((6.2, 3.95), (6.2, 3.45), color="muted", width=0.7)
    c.arrow((6.7, 1.2), (2.2, 1.2), width=0.9)
    c.arrow((6.7, 1.2), (11.2, 1.2), width=0.9)
    c.text((6.7, 0.75), "2. How far away is the electron?", color=ELECTRON)
