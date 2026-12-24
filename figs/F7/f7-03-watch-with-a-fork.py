"""F7, Chapter 3, fig:fbd-watch. From the fork of quartz to the hand of the watch."""

import math

from _f7_03 import DARK, PAPER, SHADE, page

from chb.figlib import FULL, figure


def fork(c, x, y, bend=0.0, line="solid", fill=SHADE):
    """A fork with two arms that go up from a foot. bend moves the ends of the arms apart."""
    for s in (1, -1):
        out = [(x + s * (0.62 + bend * (t / 10) ** 2), y + 2.1 * t / 10) for t in range(11)]
        inner = [(x + s * (0.22 + bend * (t / 10) ** 2), y + 2.1 * t / 10) for t in range(10, -1, -1)]
        c.path([*out, *inner], closed=True, color=DARK if line == "solid" else "muted", fill=fill, width=1.2 if line == "solid" else 0.9, dash=line)
    if line == "solid":
        c.path([(x - 0.62, y), (x + 0.62, y), (x + 0.62, y - 0.75), (x + 0.3, y - 1.05), (x - 0.3, y - 1.05), (x - 0.62, y - 0.75)], closed=True, color=DARK, fill=fill, width=1.2)


@figure("f7-03-watch-with-a-fork", size=(FULL, 2.1), kind="apparatus",
        alt="Three things in a row with arrows between them. Left a small fork of quartz with two arms, which swing apart and back, 32768 times in a second. In the middle a box with fifteen small steps that halves the number fifteen times. Right a watch whose hand takes one step in each second. An arrow under them leads back from the circuit to the fork: a voltage keeps the arms swinging.")
def watch(c):
    page(c, FULL, 2.1)
    assert 2 ** 15 == 32768
    fork(c, 1.95, 2.55, 0.32, "dashed", None)
    fork(c, 1.95, 2.55)
    c.text((1.95, 0.95), "fork of quartz", size="small")
    c.text((1.95, 0.4), "32 768 swings per second", size="small")
    c.rounded_rect(5.0, 1.9, 8.8, 4.4, 0.15, color=DARK, fill=PAPER, width=1.2)
    for k in range(15):                                                       # each step has half the height of a swing, drawn as a stair
        x, y = 5.25 + 0.22 * k, 4.05 - 0.125 * k
        c.path([(x, y), (x + 0.22, y), (x + 0.22, y - 0.125)], color="teal", width=1.6)
    c.text((6.9, 0.95), "small circuit", size="small")
    c.text((6.9, 0.4), "halves it 15 times", size="small")
    c.circle((11.75, 3.15), 1.35, color=DARK, fill=PAPER, width=1.8)
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((11.75 + 1.12 * math.cos(a), 3.15 + 1.12 * math.sin(a)), (11.75 + 1.26 * math.cos(a), 3.15 + 1.26 * math.sin(a)), color=DARK, width=1.2)
    c.segment((11.75, 3.15), (11.35, 3.75), color=DARK, width=2.4)
    c.segment((11.75, 3.15), (12.45, 3.6), color=DARK, width=1.8)
    c.segment((11.75, 3.15), (11.75, 4.25), color="#BE123C", width=1.2)
    c.circle((11.75, 3.15), 0.07, color=None, fill=DARK)
    c.text((11.75, 0.95), "hand", size="small")
    c.text((11.75, 0.4), "1 step per second", size="small")
    c.arrow((3.1, 3.6), (4.8, 3.6), color="ink", width=1.6)
    c.arrow((4.8, 2.4), (3.1, 2.4), color="muted", width=1.6)
    c.text((3.95, 3.95), "voltage", size="footnotesize")
    c.text((3.95, 2.05), "voltage", size="footnotesize", color="muted")
    c.arrow((9.0, 3.15), (10.2, 3.15), color="ink", width=1.6)
