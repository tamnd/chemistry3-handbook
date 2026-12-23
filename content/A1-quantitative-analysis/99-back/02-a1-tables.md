---
title: Tables
---

These are the numbers with which the volume calculates. Each table says for which water, which temperature and which source it holds. If another book gives you another number, look at these three before you call one of them wrong. @sec:act-three-rows has the reason.

## Acids in water, 25 °C, no other ions {#sec:a1-table-acids}

The constants hold for water in which there are hardly any ions. They are from the table in Harvey's textbook [@harveyacpka2026]. The value of the ammonium ion is the one of Volume P2 [@bates1949].

| Acid | $\mathrm{p}K_{\mathrm{a}1}$ | $\mathrm{p}K_{\mathrm{a}2}$ | $\mathrm{p}K_{\mathrm{a}3}$ | Where you meet it |
| --- | --: | --: | --: | --- |
| phosphoric acid | 2.148 | 7.199 | 12.35 | @sec:abt-distance |
| phthalic acid | 2.950 | 5.408 | | @sec:std-phthalate, @sec:abt-real |
| tartaric acid | 3.036 | 4.366 | | @sec:spc-shelf-question |
| citric acid | 3.128 | 4.761 | 6.396 | @sec:spc-crowd, @sec:abt-citric |
| ethanoic acid | 4.757 | | | @sec:abt-turn-round |
| carbon dioxide in water | 6.35 | 10.33 | | @sec:abt-gas |
| boric acid | 9.236 | | | @sec:elc-boric |
| ammonium ion | 9.25 | | | @sec:edt-buffer |

The same acids in salt water, from the digital table of IUPAC [@iupac2026]. Here the constant is written with concentrations.

| Acid | Ions in the water | $\mathrm{p}K_{\mathrm{a}1}$ | $\mathrm{p}K_{\mathrm{a}2}$ | $\mathrm{p}K_{\mathrm{a}3}$ |
| --- | --- | --: | --: | --: |
| citric acid | 0.1 mol/L, 20 °C | 2.87 | 4.35 | 5.68 |
| | 1.0 mol/L, 25 °C (assumed by the editors) | 2.63 | 4.11 | 5.34 |
| phthalic acid | 0.1 mol/L, 25 °C | 2.76 | 4.92 | |
| | 1.0 mol/L, 25 °C | 2.63 | 4.73 | |

Volumes F1 and P2 calculate the lemon with 2.96, 4.38 and 5.68, another set for 0.1 mol/L. So the same lemon has other constants there. That is no mistake: it stands in other water.

## Metals and EDTA {#sec:a1-table-edta}

The first number is the decimal logarithm of the constant for the metal ion and $\ce{Y^4-}$, at 20 °C and an ionic strength of 0.1 mol/L [@harveyformation2026]. The second one is the lowest pH at which the conditional constant reaches $10^8$. We computed it, and it leaves the partners in a buffer out.

| Metal ion | $\log_{10} K$ | Lowest pH |
| --- | --: | --: |
| $\ce{Fe^3+}$ | 25.1 | 1.1 |
| $\ce{Cu^2+}$ | 18.80 | 2.9 |
| $\ce{Pb^2+}$ | 18.04 | 3.2 |
| $\ce{Zn^2+}$ | 16.50 | 4.0 |
| $\ce{Al^3+}$ | 16.3 | 4.1 |
| $\ce{Ca^2+}$ | 10.69 | 7.6 |
| $\ce{Mg^2+}$ | 8.79 | 9.5 |
| $\ce{Ba^2+}$ | 7.86 | never |
| $\ce{Ag+}$ | 7.32 | never |

The share of EDTA that has lost all its protons follows from its six constants, 0.0, 1.5, 2.0, 2.66, 6.16 and 10.24.

| pH | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| share of $\ce{Y^4-}$ | $3.7 \times 10^{-7}$ | $2.3 \times 10^{-5}$ | $5.0 \times 10^{-4}$ | 0.0056 | 0.054 | 0.365 | 0.85 | 0.98 |

Multiply $K$ by the share, and you have the conditional constant (@sec:edt-conditional).

## Potentials {#sec:a1-table-potentials}

They are counted against the hydrogen electrode, at 25 °C. The long ladder is in Volume P2, in @sec:ele-ladder-in-numbers.

| Takes electrons and becomes | Potential, V | For which solution |
| --- | --: | --- |
| iodine, iodide | 0.534 | standard, from Volume P2 |
| iron(III), iron(II) | 0.769 | standard, from Volume P2 |
| iron(III), iron(II) | 0.767 | formal, perchloric acid of 1 mol/L [@harvey94] |
| cerium(IV), cerium(III) | 1.70 | formal, perchloric acid of 1 mol/L [@harvey94] |

## Solids {#sec:a1-table-solids}

The solubility products at 25 °C are those of @sec:solubility-product in Volume P2. A factor of 1.5 between two books is normal here, so trust the first digit.

| Solid | $K_\mathrm{sp}$ | Gravimetric factor (@def:grv-gravimetric-factor) |
| --- | --: | --- |
| $\ce{AgCl}$ | $1.8 \times 10^{-10}$ | 0.2474 for chloride, 0.7526 for silver |
| $\ce{AgBr}$ | $5.4 \times 10^{-13}$ | 0.4255 for bromide |
| $\ce{AgI}$ | $8.5 \times 10^{-17}$ | 0.5405 for iodide |
| $\ce{BaSO4}$ | $1.1 \times 10^{-10}$ | 0.4116 for sulfate |

## Activity coefficients at 25 °C {#sec:a1-table-activity}

| Ionic strength, mol/L | One charge | Two charges | Three charges |
| --: | --: | --: | --: |
| 0.001 | 0.965 | 0.87 | 0.73 |
| 0.01 | 0.902 | 0.66 | 0.40 |
| 0.1 | 0.782 | 0.37 | 0.11 |
| 0.5 | 0.734 | 0.29 | 0.06 |

This is the rule of Davies with $A = 0.509$ (@sec:act-davies). It is a rule and no measurement. Above 0.5 mol/L do not use it. For table salt there are measured values, and they turn round [@hamer1972]:

| Table salt, mol/kg | 0.001 | 0.01 | 0.1 | 0.5 | 1.0 | 1.2 | 2.0 | 4.0 | 6.0 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $\gamma_\pm$ | 0.965 | 0.903 | 0.779 | 0.681 | 0.657 | 0.655 | 0.668 | 0.783 | 0.986 |

## Four certificates {#sec:a1-table-certificates}

| Material | Certified value, with $U$ | $k$ | What hangs on it |
| --- | --- | --: | --- |
| SRM 84L, potassium hydrogen phthalate [@srm84l] | 99.9934 % ± 0.0076 % | 2.04 | acids and bases |
| SRM 136f, potassium dichromate [@srm136f] | 99.9954 % ± 0.0044 % | 2.00 | electrons |
| SRM 919b, sodium chloride [@srm919b] | 99.835 % ± 0.020 % | 2 | chloride and silver |
| SRM 186g, two phosphates [@srm186g] | pH 6.8640 ± 0.010 at 25 °C | 2.0 | the pH scale |

Careful: here the sign ± has the *wide* range of the certificate behind it, so divide by $k$ first. The paper of the last one was valid until April 2023. It is good for learning, and no laboratory may use it for a report.

## Which method for which question? {#sec:a1-table-methods}

The last column is the first thing to ask when a result looks wrong.

| Method | For example | It counts | What cheats it |
| --- | --- | --- | --- |
| titration with a base, Chapter 5 | the acid of a lemon | protons that the base can take | carbon dioxide, a second acid |
| titration with EDTA, Chapter 7 | the hardness of water | metal ions | a second metal, the wrong pH |
| titration with iodine, Chapter 8 | oxygen in a river, vitamin C | electrons | oxygen of the air, other givers of electrons |
| weighing a solid, Chapter 9 | sulfate in water | the mass of one solid | guests in the crystal, grains that slip through the filter |
| light, Chapter 10 | a dye in a drink | the light that is missing | a second colour, stray light |
| electrode, Chapter 12 | pH, fluoride | free ions, by their activity | a rival ion, the crowd of ions |

Where the method needs a line of standards, as light and electrodes do, Chapter 11 comes along. And for each of them Chapters 1 and 2 stand in front.

## Four signals of a control chart {#sec:a1-table-signals}

| You see | Think of |
| --- | --- |
| one point outside, and peace after it | a slip on one day |
| a jump, and all later points stay up or down | a new bottle, a new standard, a repair |
| a slope over weeks | something ages, maybe the control sample itself |
| a wider scatter with the same middle | something has come loose, or a new hand |

@sec:qua-four-signals has the pictures.

## People and what they did {#sec:a1-table-people}

The stories and their sources are in the notes of the chapter. We have read about most of these people in later works and not in their own papers, and the notes say where this is so.

| Who | What | Chapter |
| --- | --- | --: |
| Pierre Bouguer | 1729: equal layers take equal *shares* of the light | 10 |
| Johann Lambert | 1760: the same as a law | 10 |
| Carl Remigius Fresenius | a handbook of quantitative analysis, for most of the nineteenth century | 2 |
| Karl Friedrich Mohr | 1855: yellow chromate shows the end of a titration with silver | 9 |
| Adolf von Baeyer | 1871: reports phenolphthalein, a new dye | 5 |
| Jacob Volhard | 1874: too much silver first, and then count what is left | 9 |
| Lajos Winkler | 1888: locks the oxygen of the water into a solid, in the bottle | 8 |
| Theodore Richards, Roger Wells | 1905: silver and chlorine, ten times, on the balance | 9 |
| Max Cremer | 1906: a wall of glass carries a voltage | 12 |
| Fritz Haber, Zygmunt Klemensiewicz | 1909: an electrode of glass for acids | 12 |
| Niels Bjerrum | 1914: computes the curve, so that the dye can be chosen on paper | 4, 5 |
| Gilbert Lewis, Merle Randall | 1921: one sum for the crowd, the ionic strength | 6 |
| Peter Debye, Erich Hückel | 1923: the cloud round an ion and the limiting law | 6 |
| Kasimir Fajans | 1920s: a dye on the surface of silver chloride | 9 |
| Walter Shewhart | 1920s: a chart with a middle and two limits | 14 |
| Hans Hohn | 1937: standard additions, in a book for ores | 11 |
| Cecil W. Davies | 1938: a rule for the solutions of real laboratories | 6 |
| Gerold Schwarzenbach | 1945: claws for metal ions in the burette | 7 |
| Pierre Gy | from 1949 on: how to sample a heap | 1 |
| Gunnar Gran | around 1950: straight lines out of a bent curve | 12 |

These are twenty-four men from Europe and North America. That says who could work in a laboratory then, and whose names the books have kept. It does not say who can do it.
