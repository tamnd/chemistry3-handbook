# Citation

Z. Shkedy, M. Aerts and H. Callaert, "The Weight of Euro Coins: Its Distribution Might Not Be As Normal As You Would Expect", *Journal of Statistics Education* 14(2), 2006, <https://doi.org/10.1080/10691898.2006.11910585>. The list is the file <https://jse.amstat.org/datasets/euroweight.dat.txt>, and its description is <https://jse.amstat.org/datasets/euroweight.txt>.

Two assistants weighed 2000 new Belgian coins of one euro, one by one, on a balance with a step of 0.001 g. The balance showed 0.000 g before each coin, the doors were closed, and the work took 7 hours and 22 minutes. The coins came in eight packages of 250, and they were weighed package by package.

## File

`extract/parts.csv` has 80 rows, one for each 25 coins that follow each other in the list.

- `package`: 1 to 8, in the order of the list.
- `part`: 1 to 10 inside the package.
- `mean_g`, `s_g`: the mean and the standard deviation (with N - 1) of the 25 masses in g.

`fetch.py --write` computes the table from the list. No number was typed, and the list is not in this folder.

## Uncertainty

- The paper gives no uncertainty for a single mass. The step of the balance is 0.001 g, and the coins scatter by 0.034 g.
- The means of the packages scatter 3.5 times as much as 250 independent coins allow. The paper names no cause.
- The means of 25 neighbours inside a package scatter 1.6 times as much as independent coins allow, with the cut of `parts.csv`. Over 24 other places of the cut the mean is 1.3 times. This is our own finding and is not in the paper.
- The paper names three outliers: 7.201 g in package 3, 7.656 g in package 5 and 7.752 g in package 8. All three are in the means.
