# Citation

X. Lu, X. Luo and S. K. Matarneh, "Influence of Age at Harvest and Packaging Conditions on Color Stability of Bovine Psoas major Muscle", *Foods* 14, 2197 (2025), https://doi.org/10.3390/foods14132197, PMC12249019. The book reference is `lu2025`.

## Files

`extract/depth.csv`: the depth of the red layer in millimetres, from the table on the red color penetration depth. "film" is a tray under a film that lets air through, "gas" is a closed pack with 80 percent of oxygen and 20 percent of carbon dioxide. "young" and "mature" are the two ages of the animals. An empty place means that the authors found no red layer to measure. The standard error that they give is 0.02 mm.

`python3 -I fetch.py DIR` gets the paper and looks for each number in it. The checksum of `paper.xml` belongs to the download of 28 December 2026. An AI agent made the table with a program, and no person compared it with the paper.

## What to know before you use them

The steaks were 2 cm thick and lay at 4 degrees Celsius. The value of day 0 is that of the open steak before it was packed. The paper has a third kind of pack, and we left it out.

## Uncertainty

The table of the paper gives 0.02 mm as the standard error, pooled over the samples. Each depth is the mean of three places on one slice, measured with a digital caliper. The border of the red layer is not sharp, so another reader can put it at another place. How large that difference is, the paper does not say.
