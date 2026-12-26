# Citation

The shares of the products when chlorine or bromine takes the place of one hydrogen atom in an alkane, as six open pages of Chemistry LibreTexts print them and one open lecture of Yale gives them. The first page is https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Supplemental_Modules_(Organic_Chemistry)/Alkanes/Reactivity_of_Alkanes/Halogenation_of_Alkanes. The book references are `reusch2023`, `mcbride2011`, `clark2024`, `morsch2019`, `potsdamradicals2026`, `liu2021` and `providenceradicals2026`. Each file in `refs/` has the address, the date of the page and the licence.

## Files

| File | What it holds |
| --- | --- |
| `extract/shares.csv` | One line for each product: the alkane, the halogen, the place of the hydrogen atom that left, how many such hydrogen atoms the alkane has, the percentage, and the page or lecture |

## One pair that is printed the wrong way round

For 2-methylpropane and chlorine, four pages print 65 percent of the tertiary chloride and 35 percent of the primary one (`reusch2023`, `clark2024`, `morsch2019`, `potsdamradicals2026`). The lecture gives 36 and 64 (`mcbride2011`). The words round the numbers are the same on the four pages, so they are one source and not four. Two of the pages say in the text that a tertiary hydrogen atom reacts about 5 times as often as a primary one, or 1 to 3.5 to 5. With nine primary atoms and one tertiary atom this gives 5/14, or 36 percent, of the tertiary chloride. So the pair 36 and 64 fits the text of the pages, and the pair that they print does not. The lines stand here as printed.

`fetch.py --check` adds up each pair, counts the hydrogen atoms, and computes the factor for each hydrogen atom.

## The checksums

We saved the text of each page on 2026-12-23, and the transcript of the lecture on 2026-12-24. `SHA256SUMS` has the checksum of these texts, so that we can see in our copy which text we read. The pages can change, and the copies are not in this folder.

## Uncertainty

- Neither the pages nor the lecture name the paper or the error of a percentage. The two pairs for propane are 45 and 55 against 43 and 57, and the factor is 3.7 or 4.0.
- The pair 43 and 57 is what the rates 1 and 4 give, and the pair 36 and 64 is what the rates 1 and 5 give. The lecture calls the numbers yields. It does not say that they were measured, and so they can come from a count. Do not take them as a test of the rule.
- The first measurements are from the 1930s to the 1950s. We have not read those papers.
- Products with two or more halogen atoms are left out of the shares.
- For bromine and 2-methylpropane the page prints "99 percent" for the tertiary bromide. The 1 percent of the other product is the rest to 100, and nobody measured it to one digit.
