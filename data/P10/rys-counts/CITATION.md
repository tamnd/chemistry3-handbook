# Citation

**Invented.** Nobody counted anything, and there was no source. The set was made for this book, <https://github.com/tamnd/chemistry3-handbook>, and `fetch.py` computes a true rate and adds chance with a fixed seed. Cite the set as "invented counts, Chemistry 3.0, data set rys-counts". Do not use it as evidence about a real counter or a real shield.

## What it is

Four small tables for Chapter 5 of P10. `background.csv`: the empty room, 60 minutes at a true 25 counts per minute. `distance.csv`: five distances, a true net rate of 2000 per minute at 10 cm and the law of the square. `lead.csv`: a distance of 20 cm and lead of 0 to 20 mm, for a narrow beam of 661.7 keV photons. `water.csv`: counts without background behind 0 to 15 cm of water, for a narrow beam of 511 keV photons, for one problem.

## Numbers that go in

The attenuation coefficients 0.1102 cm²/g for lead and 0.0960 cm²/g for water are single values from the database XCOM of the National Institute of Standards and Technology (<https://physics.nist.gov/PhysRefData/Xcom/html/xcom1.html>, `nistxcom2026` in `refs/`), and the density of lead is 11.35 g/cm³ (`hubbell2004`).

## Uncertainty

Each count is drawn from a bell whose width is the square root of the true count. A real series has more faults: a counter that is busy, scattered photons, a source that is not small.
