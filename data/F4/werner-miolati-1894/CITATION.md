# Citation

A. Werner, A. Miolati, "Beiträge zur Konstitution anorganischer Verbindungen. II. Abhandlung", *Zeitschrift für physikalische Chemie* 14, 506 to 521, 1894. The book reference is `wernermiolati1894`. The numbers come from the scan of the journal at the Internet Archive, https://archive.org/details/sim_zeitschrift_physikalische_chemie_1894_14, read on 2026-12-23.

## Files

- `extract/groups.csv`: the big table of pages 507 and 508, with 32 salts at 25 °C and at a dilution of 1000 L for each mole. `ions_outside` is the group of the paper: how many ions stand outside the bracket.
- `extract/formulas.csv`: a formula for each of these 32 salts. The table prints none for the salt of Drechsel. Its formula is on page 510, below the second drawing.
- `extract/dilution.csv`: tables of pages 511, 519 and 520, the same salts at more than one dilution. Page 519 is at 1 °C.
- `extract/first-hour.csv`: the two runs of page 518 with Dichrokobaltchlorid, [CoCl2(H2O)(NH3)3]Cl, at 1 °C. Minute 0 is what the paper calls the first measurement ("Erste Messung").

| Column | What it holds |
| --- | --- |
| `name_in_the_paper` | the German name, as printed |
| `formula` | the formula of the paper, written by us in the order of today |
| `litres` | the dilution: the volume of solution, in L, that holds one mole of the salt |
| `mu`, `mean`, `mu1`, `mu2` | the molecular conductivity µ, in the units of 1894; `mu1` and `mu2` are two measurements and `mean` is their mean in the paper |

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed later, from the images again, and it has the three tables of numbers with all their columns. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. `formulas.csv` was typed only once, because it changes the order of the symbols and is not a copy of the page. On the same day a second reader, which is also a program, compared each number of `extract/` with the images of pages 507, 508, 511, 518, 519 and 520 and found no difference. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Uncertainty

- Two measurements of one solution at 25 °C differ by at most 4.6 units (Nitratokobaltchlorid at 500 L).
- Some formulas of the paper have misprints. Page 508 prints Roseokobaltbromid with four ammonias and two bromines, and Roseotetraminkobaltbromid with three ammonias and two bromines, but the group and the names need five, four and three bromines. Page 511 has five ammonias in Platomonodiamminchlorid and three free chlorines in Chloropurpureokobaltchlorid. Our `formula` follows the big table and the names.
- The ranges that the paper gives on page 508 leave out four values of its own table: 115.8, 228.9, 431.6, and the 522.9 of the salt with four ions.
- The units are those of 1894. We did not turn them into units of today; the numbers can be compared with one another.
