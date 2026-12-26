# Citation

U.S. Environmental Protection Agency, *EPA Long-Term Monitoring of Acidified Surface Waters (LTM)*, version 1.3, with data from 1980 to 2024, <https://doi.org/10.23719/1518546>. Files `LTM_Data_2025_9_23.xlsx` and `Site_Information_2025_9_23.xlsx`.

The book reference is `epaltm2025`.

## What it holds

- `extract/ponds.csv`: each sample of two ponds in Hancock County, Maine, from 1983 to 2024. Mud Pond lies at 44.633 N, 68.091 W, and Salmon Pond at 44.631 N, 68.086 W, about 400 m apart. The ions are in microequivalents per litre. A place is empty when the source has no number there. `anc_ueq_l` is the acid neutralizing capacity, found with a titration. `ph_open_to_air` was measured after air had been led through the sample.
- `extract/lakes.csv`: 76 lakes of New York, Maine and Vermont, with the mean of all samples from 2015 on.

## Uncertainty

- The file gives no error for one value. The two ponds have three or four samples a year, so a mean of five years has 13 to 20 bottles behind it.
- A sample is one bottle from one day. Snow melt can make the water sour for some weeks, and such days are easily missed.
- The sums of plus and minus of the listed ions do not agree in Mud Pond, because the file does not list H+ and aluminium as charges. The book uses this gap.
- In brown lakes acids from the soil lower the pH, and the acid neutralizing capacity by itself does not give the pH.
