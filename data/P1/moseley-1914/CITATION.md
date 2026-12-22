# Citation

H. G. J. Moseley, "The high-frequency spectra of the elements", *Philosophical Magazine*, series 6, volume 26 (1913), pages 1024 to 1034, <https://doi.org/10.1080/14786441308635052>, Table I on page 1028; and "Part II", volume 27 (1914), pages 703 to 713, <https://doi.org/10.1080/14786440408635141>, Table I on page 708 and Table II on page 710.

The references of the book are `moseley1913` and `moseley1914` in `refs/`. The pages were read as pictures on the Internet Archive:

- leaf n1105 of <https://archive.org/details/londonedinburg6261913lond>;
- leaves n739 and n741 of <https://archive.org/details/londonedinburg6271914lond>.

## What was measured

Fast electrons hit the element, or a compound of it, in a tube with nearly no air. The X-rays went to a crystal of potassium ferrocyanide. A photographic plate showed the angles at which the crystal sent them on. The wavelength comes from the angle and the distance of the layers in the crystal.

## Files

| File | What it holds |
| --- | --- |
| `extract/k-lines.csv` | Table I of 1914: 21 elements, the wavelengths of the lines α and β in 10⁻⁸ cm (100 pm), his Q, and the atomic number N that he gave |
| `extract/l-lines.csv` | Table II of 1914: 24 elements, the lines α, β, φ and γ in 10⁻⁸ cm, his Q, and N. The brackets of praseodymium are his: he could not see this line apart from one of lanthanum |
| `extract/weights-1913.csv` | From Table I of 1913: the atomic weight in use at that time, the two wavelengths from the third order, their ratio, Q and N. Scandium has a weight and no lines |

Q is the root of the frequency, divided by the root of 3/4 (K lines) or 5/36 (L lines) of the Rydberg frequency.

## Two typings

Each table was typed two times, by a program that reads images: first from the whole page, and then from enlarged pieces of it. The two typings are the same in each cell. The same program made both, so this check is weaker than two separate readers. Two stronger ones: `fetch.py` computes Q again from each wavelength of the α line and compares the wavelengths of 1913 and 1914; and the text layer of the scan of 1914, which another program made, has 148 of the 183 numbers of the two tables. The other 35 are damaged in that layer. No person has compared the tables with the pages yet.

## Uncertainty

- Moseley gives no error for each line. The scatter of the roots about a straight line for the ten metals of 1913 is 0.07 percent, which is 0.14 percent in the wavelength.
- All wavelengths may be too long or too short by one common factor, because the distance of the layers in the crystal is behind each of them. Compared with values of today (NIST Standard Reference Database 128), the L lines of Mo, Ru, Nd, Sm, Er, W and Os are 0.3 to 0.7 percent too long.
- The K lines from yttrium on have only three digits.

## Misprints and misfits

The extract has the numbers as they are printed.

- Table I of 1914, manganese, β: 1.818 is printed. The table of 1913 has 1.918, and the graph of 1914 (page 709) has the line at the place of 1.918.
- Table I of 1914, molybdenum: the wavelength 0.721 gives Q = 41.05, and 41.2 is printed.
- Table II of 1914, "Holmium", N = 66: number 66 is dysprosium, and holmium is 67. The line at 1.914 is that of dysprosium (1.9088 today). That of holmium is at 1.8451. In the graph of 1914 the names Ho and Ds stand at 66 and 67.
