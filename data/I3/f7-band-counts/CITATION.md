# Citation

No outside source. The counts are those of Chapter 9 of the book F7 of this handbook, where they follow from the symmetry. `fetch.py` finds them a second time with a model of springs and arrows: <https://github.com/tamnd/chemistry3-handbook/blob/main/data/I3/f7-band-counts/fetch.py>.

## Files

| File | What it holds |
| --- | --- |
| `extract/counts.csv` | seven shapes with their CO: the rows of the motions, and the number of bands in the infrared and in the Raman spectrum, from F7 and from the model |
| `extract/lines.csv` | computed spectra of three CO: the shape with three CO at right angles, fitted to two measured bands, and three shapes foretold with the same springs: three CO with two of them across from each other, and four CO in both ways |
| `extract/angles.csv` | for two equal CO on one metal: the strength of the band in step over the strength of the band against each other, for ten angles; the same for three equal CO with three equal angles |

## Uncertainty

- The counts are exact, as the largest number of bands that the symmetry allows. A real spectrum can show fewer, because a band is weak or lies under another one, and more, because the surroundings in a solid are not regular.
- The bands of `lines.csv` are computed and not measured. The two springs of the first shape are fitted to 1934 and 1835 cm⁻¹ of molybdenum with three CO and three triphenylphosphine. For the second shape we chose how much stiffer a CO is when another CO sits across from it: 2, 4 or 6 percent. We found no open spectrum to test the choice.
- The strengths count each CO as one arrow of equal length at exactly 90 degrees. In a real molecule the motion in which all CO swing in step is often stronger than that.
