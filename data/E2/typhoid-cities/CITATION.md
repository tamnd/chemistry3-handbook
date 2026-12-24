# Citation

M. T. Phillips, K. A. Owers, B. T. Grenfell and V. E. Pitzer, *Changes in historical typhoid transmission across 16 U.S. cities, 1889-1931: Quantifying the impact of investments in water and sewer infrastructures*, PLOS Neglected Tropical Diseases **14**, e0008048 (2020), <https://doi.org/10.1371/journal.pntd.0008048>. Book reference: `phillips2020`.

The files are in the folder of the authors, <https://github.com/mailephillips/Historical-Typhoid>, read on 2026-12-24: `data.zip` with the deaths of each four weeks and `monthly_pops.zip` with the people. The deaths were counted by the health offices of the towns in their time and typed later by Project Tycho.

## What it holds

`extract/deaths.csv`: for Chicago, Cincinnati, Cleveland, Milwaukee and New York and each year from 1889 to 1931 the deaths from typhoid, the people, and the deaths for each 100,000 people.

`fetch.py --check` compares the sum of each town with Table 2 of the paper. All five agree within one death.

## Uncertainty

- **Filled gaps.** Some weeks were missing in the old reports, and the authors filled them with a model. We took the filled series, as they did. The weeks without a death in Cincinnati that the book names (1906: 2, 1908: 18, 1915: 29, 1923: 42, 1931: 50) are counted in `cincinnatiimputed13.csv`, in years without a filled week.
- **What was called typhoid.** The authors say that the counts suffer from wrong diagnoses in both directions. These are deaths, and the number of all cases is not here.
- **The people** of each year are estimates from the census office. New York grew by a union of five parts in 1898. The authors corrected both the people and the deaths for it, and for the deaths they had numbers from Brooklyn only and multiplied them by 1.28.
- **Philadelphia is left out.** Its file has 16,080 deaths and the table of the paper 13,927. We do not know why.
- The dates of the filters and of the chlorine are in the supplement of the paper. For Cleveland two of its tables do not agree on the filter, 1913 and 1917, so our figure does not show it.
