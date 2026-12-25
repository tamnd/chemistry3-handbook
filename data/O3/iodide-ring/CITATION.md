# Citation

J. Mikosch, M. Weidemüller and R. Wester, "On the dynamics of chemical reactions of negative ions", arXiv 1006.3851 (2010), https://arxiv.org/abs/1006.3851, Figure 6 and the text of its Section V. The book reference is `mikosch2010`. The images are from J. Mikosch and others, *Science* 319 (2008), 183 to 186, of which we read the abstract (`mikosch2008`).

The energy that is set free, 0.55 eV, is from M. Stei and others, arXiv 1710.07786, https://arxiv.org/abs/1710.07786 (`stei2016`). The masses are standard atomic weights, rounded.

## What it is

Chloride meets iodomethane in crossed beams, and a camera draws a map of the velocity of the iodide. This folder has numbers only: the energies, the radius of the largest circle in each of the two images, and the share that the authors give for the turn of the molecule. No picture is copied.

## Files

| File | What it holds |
| --- | --- |
| `extract/two-images.csv` | One row for each image: collision energy, energy set free, radius of the outer circle as we read it, our error of reading, the edge of the bright disc in the slow image as we read it (the edge is soft, so its error is 50 m/s), a few words on where most of the iodide is, and the share of the roundabout |
| `extract/masses.csv` | Four masses in g/mol |

`fetch.py --check` computes the largest possible speed of the iodide from the energies and the masses, and compares it with the circles. It gives 638 and 1,030 m/s.

## Uncertainty

- The radii were read from the image of a page, 12 m/s for each point of the image. We give 20 m/s as the error. A program read them twice, and no person has compared them.
- The authors give no error for the energies in the text. "About 10 percent" for the turn is their word.
- The comparison is no independent test: the authors drew the circles from the same energies. It shows that we use the energies as they did.
