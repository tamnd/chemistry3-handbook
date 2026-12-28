---
title: Tables
---

These are the numbers that several chapters share, with the digits of their sources. "Measured" means by the authors of the source, for this handbook has measured nothing. "Computed" means by us. The half-lives stand in @sec:p10-list-of-nuclei.

## A. How many atoms stand behind one becquerel? {#sec:p10-table-atoms}

Computed from the half-lives [@iaealivechart2026] with @eq:clk-atoms-behind. One decay per second is a different heap for each nuclide.

| Nuclide | Atoms behind 1 Bq | Nuclide | Atoms behind 1 Bq |
| :------------- | ---: | :------------- | ---: |
| flerovium-289 | 3.5 | lutetium-177 | $8.3 \times 10^{5}$ |
| fluorine-18 | $9.5 \times 10^{3}$ | iodine-131 | $1.0 \times 10^{6}$ |
| technetium-99m | $3.1 \times 10^{4}$ | beryllium-7 | $6.6 \times 10^{6}$ |
| molybdenum-99 | $3.4 \times 10^{5}$ | polonium-210 | $1.7 \times 10^{7}$ |
| radon-222 | $4.8 \times 10^{5}$ | cobalt-60 | $2.4 \times 10^{8}$ |
| strontium-90 | $1.3 \times 10^{9}$ | technetium-99 | $9.6 \times 10^{12}$ |
| caesium-137 | $1.4 \times 10^{9}$ | potassium-40 | $5.7 \times 10^{16}$ |
| radium-226 | $7.3 \times 10^{10}$ | uranium-238 | $2.0 \times 10^{17}$ |
| carbon-14 | $2.6 \times 10^{11}$ | thorium-232 | $6.4 \times 10^{17}$ |

## B. How firmly is a nucleus held? {#sec:p10-table-binding}

Energy for each particle of the nucleus, computed from the masses of 2020 [@wang2021b] with @eq:nls-binding.

| Nucleus | MeV for each particle | Nucleus | MeV for each particle |
| :--------- | ---: | :--------- | ---: |
| hydrogen-2 | 1.112 | iron-56 | 8.790 |
| hydrogen-3 | 2.827 | iron-58 | 8.792 |
| helium-3 | 2.573 | nickel-60 | 8.781 |
| helium-4 | 7.074 | nickel-62 | 8.795 |
| lithium-7 | 5.606 | tin-120 | 8.504 |
| carbon-12 | 7.680 | barium-138 | 8.393 |
| oxygen-16 | 7.976 | lead-208 | 7.867 |
| calcium-40 | 8.551 | uranium-238 | 7.570 |

The top is nickel-62, and iron-56 comes third (@ex:nls-iron-and-nickel).

What a decay sets free, from the same masses with @eq:nls-released. It is the energy of all pieces together, and a neutrino often takes a part of it away.

| Decay | MeV | Decay | MeV |
| :----------------------- | ---: | :----------------------- | ---: |
| tritium, beta | 0.0186 | caesium-137, beta | 1.176 |
| carbon-14, beta | 0.156 | potassium-40, beta | 1.311 |
| strontium-90, beta | 0.546 | yttrium-90, beta | 2.276 |
| beryllium-7, capture | 0.862 | uranium-238, alpha | 4.270 |
| radium-226, alpha | 4.871 | polonium-210, alpha | 5.407 |

## C. The staircase from uranium to lead {#sec:p10-table-staircase}

The main road, with the half-lives of [@iaealivechart2026]. Small side doors, each with less than one decay in a hundred, are left out (@sec:clk-staircase).

| Step | Nuclide | Way down | Half-life |
| ---: | :-------------- | :------- | ---------------: |
| 1 | uranium-238 | alpha | 4.468 billion years |
| 2 | thorium-234 | beta | 24.16 days |
| 3 | protactinium-234, excited | beta | 1.159 min |
| 4 | uranium-234 | alpha | 245,500 years |
| 5 | thorium-230 | alpha | 75,580 years |
| 6 | radium-226 | alpha | 1,600 years |
| 7 | radon-222 | alpha | 3.822 days |
| 8 | polonium-218 | alpha | 3.097 min |
| 9 | lead-214 | beta | 27.06 min |
| 10 | bismuth-214 | beta | 19.71 min |
| 11 | polonium-214 | alpha | 163.5 µs |
| 12 | lead-210 | beta | 22.20 years |
| 13 | bismuth-210 | beta | 5.012 days |
| 14 | polonium-210 | alpha | 138.4 days |
| 15 | lead-206 | stays | |

Eight alpha steps take 32 from the mass number, and $238 - 32 = 206$. They take 16 from the charge, six beta steps give 6 back, and $92 - 16 + 6 = 82$. All steps together set 51.7 MeV free.

## D. What a counter can see {#sec:p10-table-counter}

Computed with @eq:sur-critical and @eq:sur-detect for a background of 2 counts in a minute. The last column is the smallest rate above the background that such a counter finds in 95 cases of 100.

| Time | Background counts $B$ | $L_\mathrm{C}$ | $L_\mathrm{D}$ | Rate in counts per minute |
| -------: | ---: | ---: | ---: | ---: |
| 10 min | 20 | 10.4 | 23.5 | 2.35 |
| 100 min | 200 | 32.9 | 68.5 | 0.69 |
| 1000 min | 2000 | 104 | 211 | 0.21 |

A hundred times the time makes the rate 11 times smaller, and not 100 times.

## E. How far do rays go? {#sec:p10-table-range}

Gamma rays have no end, only a layer that halves them. The values of $\mu$ are from [@nistxcom2026; @hubbell2004], the layers are computed with @eq:rys-half-layer. They are true for a narrow beam (Chapter 5).

| Ray | $\mu$ of water in 1/cm | Half in water | $\mu/\rho$ of lead in cm²/g | Half in lead |
| :-------------------------- | ---: | ---: | ---: | ---: |
| technetium-99m, 140.5 keV | 0.154 | 4.5 cm | 2.37 | 0.26 mm |
| two photons of a positron, 511 keV | 0.0960 | 7.2 cm | 0.156 | 3.9 mm |
| caesium-137, 661.7 keV | 0.0858 | 8.1 cm | 0.110 | 5.5 mm |
| potassium-40, 1461 keV | 0.0583 | 11.9 cm | 0.0530 | 11.5 mm |

Charged particles have an end [@niststar2026]. For beta rays the table takes the largest energy, and most of them stop earlier.

| Particle | In air | In water |
| :-------------------------- | ---: | ---: |
| alpha, 5.49 MeV | 4.15 cm | 43 µm |
| electron of tritium, 18.6 keV | 0.7 cm | 7.5 µm |
| electron of carbon-14, 156 keV | 28 cm | 0.30 mm |
| electron of potassium-40, 1311 keV | 6 m | 6 mm |

## F. Doses, with their time and their people {#sec:p10-table-dose}

Means of groups. The dose of a single person can be ten times higher. A line without its time means nothing (@sec:dse-fair).

| What | Dose in mSv | In which time |
| :-------------------------------------------- | ---: | :------------------ |
| a banana [@epafoodradioactivity2026] | 0.0001 | once |
| a flight from New York to Los Angeles [@epacosmic2026] | 0.02 to 0.05 | some hours |
| a flight from Tokyo to Frankfurt [@yasuda2026] | 0.051 | 14 hours |
| a picture of the chest [@epadose2026] | 0.1 | once |
| the potassium of the body [@unscear2024annexb] | 0.17 | a year |
| other countries of Europe after April 1986 [@unscearchernobyl2026] | below 1 | the first year |
| all natural sources, mean of the world [@unscear2024annexb] | 3.0 | a year |
| all sources, mean of the United States [@epadose2026] | 6.2 | a year |
| a CT examination, typical [@unscearchernobyl2026] | 9 | once |
| people who stayed in areas with fallout [@unscearchernobyl2026] | 9 | twenty years |
| 115,000 people who had to leave in 1986 [@unscearchernobyl2026] | 30 | 1986 |
| 530,000 recovery workers [@unscearchernobyl2026] | 120 | 1986 to 1990 |

This table is for thinking about groups and for planning. It says nothing about you, and it is no reason to have an examination or to refuse one. A doctor weighs that (@sec:pet-two-pans).

## G. One age, three doubts {#sec:p10-table-calibration}

What the curve of 2020 makes out of a radiocarbon age, computed with `data/P10/intcal20` [@reimer2020]. BP counts from 1950.

| Age in years BP | 95 percent chance for these years BC, with the share of each piece in percent |
| :--------------- | :---------------------------------------------------------------- |
| 2250 ± 100 | nearly all of it in one long range, 546 to 40 (small pieces from 737 to 649) |
| 2250 ± 25 | 389 to 350 (31), 311 to 207 (64) |
| 2250 ± 12 | 387 to 352 (37), 289 to 227 (55), 221 to 209 (4) |
| 2450 ± 25 | 751 to 414, in four pieces |

The better count does not make one short range. It shows two (@sec:old-same-height-twice). At 2450 the curve is flat, and a better count helps little (@sec:old-flat-part).

## H. The pieces of a split {#sec:p10-table-pieces}

Uranium-235 with a slow neutron. Atoms for 100 splits, after all short mothers have decayed, from the evaluated yields in `data/P10/split-yields` [@iaealivechart2026]. Each split gives two pieces, so all masses together give 200.

| Mass number | Atoms for 100 splits | Mass number | Atoms for 100 splits |
| :---------------- | ---: | :---------------- | ---: |
| 90, strontium | 5.73 | 134 | 7.76 |
| 95 | 6.55 | 137, caesium | 6.22 |
| 99, molybdenum | 6.13 | 140, barium | 6.31 |
| 117 | 0.012 | 147 | 2.23 |
| 131, iodine | 2.88 | | |

A line with a name counts this nuclide only. The two humps stand near 95 and near 138, and the valley between them is some 500 times lower. @sec:spt-two-humps tells what is known about the reason.

## I. Caesium in Europe {#sec:p10-table-caesium}

Caesium-137 in 1.32 million km² from France to northern Italy, from [@meusburger2020]. One petabecquerel is $10^{15}$ Bq. Fallout from the tests in the air and from April 1986 stand apart.

| When | From the tests in PBq | From April 1986 in PBq |
| :----- | ---: | ---: |
| 1963 | 3.9 ± 0.7 | |
| 1986 | 2.3 ± 0.4 | 3.1 ± 0.6 |
| 2009 | 1.4 ± 0.3 | 1.8 |

Half of 160 sampled fields had less than 2349 Bq/m² in 2009, and this is 0.73 ng of caesium for a square metre. The highest had 52,370 Bq/m², or 16 ng.

Two ratios tell where caesium is from. Caesium-134 to caesium-137, in becquerels, was 0.55 in 1986 [@unscear2020annexb]. Caesium-135 to caesium-137, in atoms, is 1.99 for the tests and 0.53 for 1986 [@stager2023]. At the end of 2026, 39 percent of the caesium-137 of April 1986 is left, and 38 percent of the strontium-90.
