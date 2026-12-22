# Citation

J. J. Balmer, "Notiz über die Spectrallinien des Wasserstoffs", *Annalen der Physik und Chemie* 261 (1885) 80-87, doi: 10.1002/andp.18852610506.

The book reference is `balmer1885` in `refs/balmer1885.yaml`. The numbers were read from the English translation of H. A. Boorse and L. Motz, completed by C. Giunta, at <https://web.lemoyne.edu/giunta/balmer.html>. The table there was typed by C. Giunta from the German paper. We did not see the German print.

## What was measured

Seven observers measured lines of hydrogen, and Balmer put them into one table. The first five have lines that an eye can see. Huggins has lines in the light of white stars. Four observers also measured the line H-I of the sun, which belongs to calcium.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | 29 lines: the observer, the element (H or Ca), the whole number m of Balmer's formula, and the wavelength in units of 10⁻⁷ mm (0.1 nm) |
| `extract/basic-length.csv` | The mean of the length h of each observer, as Balmer printed it |

`fetch.py` reads both files from the web page. Nothing was typed by hand.

## Uncertainty

- The table gives no errors. The four values of h from the lines of one observer differ by 0.02 to 0.6 units for the visible lines, and by up to 1.8 units for the ultraviolet ones.
- The means of the observers differ by 3.4 units, or 0.09 percent. This is an error of the scale: it moves all lines of one observer together.
- The wavelengths are in air. The paper does not give its temperature or pressure.

## Misprints and misfits

- Vogel, m = 11: the web page has 6769 and calls it a misprint for 3769. The extract has 3769.
- Our mean of h from Vogel's five lines is 3644.27, and Balmer printed 3644.379. For Huggins it is 3643.838, and Balmer printed 3643.846. We do not know how he rounded or weighed these lines.
