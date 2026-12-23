# Citation

- European Food Safety Authority, "Caffeine", <https://www.efsa.europa.eu/en/topics/topic/caffeine>, read on 2026-12-23. The page explains the scientific opinion of May 2015. The book reference is `efsacaffeine2015` in `refs/efsacaffeine2015.yaml`.
- Regina Ewa Wierzejska and Iwona Gielecińska, "Evaluation of the Caffeine Content in Servings of Popular Coffees in Terms of Its Safe Intake: Can We Drink 3-5 Cups of Coffee per Day, as Experts Advise?", Nutrients 16 (2024), 2385, <https://doi.org/10.3390/nu16152385>, Tables 1, 2 and 3. The book reference is `wierzejska2024`.

## Files

| File | What it holds |
| --- | --- |
| `extract/servings.csv` | Seven servings of the EFSA page with their amount and the milligrams of caffeine |
| `extract/outlets.csv` | Table 1 of the paper: caffeine in one serving, in mg, for 13 outlets in Poland and four drinks: mean, standard deviation, lowest and highest sample. The outlets have numbers in the order of the table, and no names |
| `extract/classes.csv` | Table 2 of the paper: how many samples of each drink had less than 75 mg, from 75 to 200 mg, and more than 200 mg in one serving. The last column is the mean of one serving in percent of 400 mg, from Table 3 |

## Uncertainty

- EFSA writes that the content of caffeine and the size of a portion are different within and between countries, and gives the seven amounts as useful guidelines.
- The paper gives the mean and the standard deviation of the samples of one outlet. This shows how different the servings were, and not how good the measurement was. The single samples are not published.
- Some samples of the paper are a mixture of 3 to 6 servings of one shop, so single servings can be further apart than the table says.
- The paper bought its coffee in Poland from 2021 to 2024. It says nothing about the coffee of another country.
