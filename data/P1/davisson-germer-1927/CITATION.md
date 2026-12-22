# Citation

C. Davisson and L. H. Germer, "Diffraction of Electrons by a Crystal of Nickel", *Physical Review* 30 (1927), pages 705 to 741, <https://doi.org/10.1103/PhysRev.30.705>, Table I on page 722 and Table II on page 725.

The reference of the book is `davisson1927` in `refs/`. The paper was read as a scan on the site of a university, whose address is in `fetch.py`.

## What was measured

A beam of electrons falls straight on the face of a crystal of nickel. A small box on an arm collects the electrons that leave at an angle from the way back. The voltage of the beam is raised step by step, and at some voltages a strong beam leaves at some angle.

## Files

| File | What it holds |
| --- | --- |
| `extract/deep-beams.csv` | Table I, 21 beams that need many layers of the crystal: the azimuth, the voltage, the wavelength in Å that the authors compute from it with the root of 150/V, the angle, the intensity on a scale of their own, and the intensity against the background. For two beams the angle is only known to be less than 20 degrees |
| `extract/surface-beams.csv` | Table II, 16 readings of beams that come from the first layer: the azimuth, the angle, the voltage at which the current is largest, and the root of the voltage times the sine, as the authors printed it |

The azimuth is the direction on the face of the crystal in which the box stands. For 111 and 100 the rows of atoms are 2.15 Å apart, and for 110 they are half of 2.48 Å apart (pages 723 and 724).

## Two typings

The numbers were typed from the picture of the pages. The second typing is the text layer of the scan, which another program made. A script read the rows there. It took out blanks inside the numbers and set a few damaged signs right: the heads of the three groups, the sign for "less than", and the ring of 50°. No number was changed. The two agree in every cell. A second check is in `fetch.py`: it computes the wavelengths and the products of the authors again from the voltages and the angles. No person has compared the tables with the pages yet.

## Uncertainty

- The authors give no error for a single reading. In Table II the voltages are read from curves to half a volt, and the angles are set in steps of 5 degrees.
- 15 of the 16 readings of Table II agree with the wavelength of de Broglie within 3 percent. The one at 35.0 V and 65 degrees is 6 percent off, and the paper does not say why.
- In Table I the angles are too small for the rule of the rows, by up to 6 degrees. The authors write that the apparatus may not have been straight, and that they are not certain of it (page 730).
