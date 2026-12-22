"""F1, Chapter 10, fig:wav-ladder. Six things that swing, on a scale of powers of ten."""

import math

from _f1_10 import CH3, FIRST, MHZ, SECOND

from chb.figlib import FULL, figure

C = 299792458.0
THINGS = [                         # words, frequency in Hz, height of the words, colour
    ("pendulum of 1 m\n0.50 Hz, 2.0 s", 1 / (2 * math.pi * math.sqrt(1 / 9.81)), 1.0, FIRST),
    ("tuning fork\n440 Hz, 2.3 ms", 440.0, 2.6, FIRST),
    ("ethanol, the hum\n1,410 Hz, 0.71 ms", -CH3, 1.0, SECOND),
    ("hydrogen nuclei\n400 MHz, 2.5 ns", MHZ * 1e6, 1.0, SECOND),
    ("carbon dioxide\n70.4 THz, 14.2 fs", C * 234900, 2.6, SECOND),
    ("green light\n545 THz, 1.8 fs", C / 550e-9, 1.0, FIRST)]
assert [f"{f:.3g}" for _, f, _, _ in THINGS] == ["0.498", "440", "1.41e+03", "4e+08", "7.04e+13", "5.45e+14"]
assert [f"{1 / f:.3g}" for _, f, _, _ in THINGS] == ["2.01", "0.00227", "0.000709", "2.5e-09", "1.42e-14", "1.83e-15"]


@figure("f1-10-ladder", size=(FULL, 2.3), kind="drawing",
        alt="A level scale from 1 Hz to 1000 THz with a step of a factor of 1000. On it stand a pendulum of 1 m at 0.5 Hz, a tuning fork at 440 "
            "Hz, the hum of ethanol at 1410 Hz, hydrogen nuclei at 400 MHz, carbon dioxide at 70.4 THz and green light at 545 THz.")
def ladder(c):
    u = 0.9
    c.path([(-0.9 * u, 0), (15.9 * u, 0)], width=1.0, arrow="->")
    for k, (above, below) in enumerate((("1 Hz", "1 s"), ("1 kHz", "1 ms"), ("1 MHz", "1 µs"), ("1 GHz", "1 ns"), ("1 THz", "1 ps"), ("1,000 THz", "1 fs"))):
        x = 3 * k * u
        c.tick((x, 0), (0, 1), length=7, width=0.9)
        c.text((x, 0), above, pos="below", gap=6)
        c.text((x, -0.5), below, pos="below", gap=6, color="muted")
    for words, f, h, colour in THINGS:
        x = math.log10(f) * u
        c.segment((x, 0), (x, h), color=colour, width=0.8)
        c.point((x, 0), color=colour, r=2.6)
        name, numbers = words.split("\n")
        shift = 1.25 if name in ("ethanol, the hum", "green light") else 0
        c.text((x + shift, h + 0.62), name, pos="above", gap=1, color=colour)
        c.text((x + shift, h), numbers, pos="above", gap=2, color=colour)
    c.view(-1.6, 15.9, -1.3, 4.1)
