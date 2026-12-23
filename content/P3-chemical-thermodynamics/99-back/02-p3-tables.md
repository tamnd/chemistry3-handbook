---
title: Tables
---

These are the numbers and the formulas with which the volume calculates. Each table says which temperature, which pressure and which source it holds for. If another book gives you another number, look at these three before you call one of them wrong.

## The formulas and when they hold {#sec:p3-table-formulas}

The last column is the one to read first.

| Formula | Number | It holds when |
| ------------------------------ | -------------- | ------------------------------ |
| $\Delta U = q + w$ | @eq:acc-first-law | the system is closed; always |
| $w = -p_\mathrm{ext}\,\Delta V$ | @eq:acc-work | the pressure outside is constant |
| $w = -nRT\ln(V_2/V_1)$ | @eq:acc-w-isothermal | ideal gas, slowest path, constant $T$ |
| $\Delta H = \Delta U + \Delta n_\mathrm{gas}RT$ | @eq:acc-dn-gas | constant $T$, ideal gases, volumes of liquids and solids left out |
| $\mathrm{d}\,\Delta H/\mathrm{d}T = \Delta C_p$ | @eq:tab-kirchhoff | constant pressure, no melting and no boiling on the way |
| $\mathrm{d}S = \mathrm{d}q_\mathrm{rev}/T$ | @eq:one-entropy | the heat of the *slowest* path |
| $\mathrm{d}S \ge \mathrm{d}q/T$ | @eq:one-clausius | closed system; $T$ is that of the bath; equal only on the slowest path |
| share of work $\le 1 - T_\mathrm{c}/T_\mathrm{h}$ | @eq:one-carnot | an engine between two baths |
| $\Delta S^\circ = \sum S^\circ(\text{products}) - \sum S^\circ(\text{reactants})$ | @eq:low-reaction | all from one table, each times its number in the equation |
| $\Delta G = \Delta H - T\,\Delta S$, and it falls | @def:gib-gibbs-energy | constant $T$ and $p$, no work but that of the pressure |
| $\Delta A = \Delta U - T\,\Delta S$, and it falls | @def:gib-helmholtz-energy | constant $T$ and $V$, no work at all |
| most work $= -\Delta G$ | @eq:gib-most-work | constant $T$ and $p$; the push of the air is not counted |
| $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$ | @eq:gib-maxwell-g | a pure substance or a fixed mixture |
| $(\partial(G/T)/\partial(1/T))_p = H$ | @eq:gib-gibbs-helmholtz | constant pressure |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B}$ | @eq:mix-activity | always; it defines the activity |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln(p_\mathrm{B}/p^\circ)$ | @eq:pot-gas-in-mixture | ideal gases |
| $\tilde\mu = \mu + zF\varphi$ | @eq:pot-electrochemical | ions in two solutions with one solvent |
| $\mathrm{d}p/\mathrm{d}T = \Delta H/(T\,\Delta V)$ | @eq:ice-clapeyron | along the line of two phases |
| $\mathrm{d}\ln p/\mathrm{d}T = \Delta_\mathrm{vap}H/(RT^2)$ | @eq:ice-cc-slope | the vapour is ideal and far larger than the liquid |
| $\mathcal{F} = C - P + 2$ | @eq:ice-phase-rule | balance, with $T$ and $p$ the only things from outside |
| $p_\mathrm{B} = x_\mathrm{B}\,p_\mathrm{B}^*$ | @eq:mix-raoult | the molecules are alike, or B is nearly pure |
| $p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B}$ | @eq:mix-henry | B is rare |
| $\Delta T = K_\mathrm{f}\,b$ | @eq:osm-freezing | a thin solution, and $b$ counts all particles |
| $\Pi = cRT$ | @eq:osm-van-t-hoff | a thin solution, and $c$ counts all particles |
| $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ | @eq:ext-quotient | always with activities |
| $\Delta G^\circ = -RT\ln K$ | @eq:ext-rule | the same table and the same temperature on both sides |
| $\mathrm{d}\ln K/\mathrm{d}(1/T) = -\Delta H^\circ/R$ | @eq:sqz-van-t-hoff | always, with the heat of this temperature |
| $K_3 = K_1K_2$ | @eq:cou-multiply | reaction 3 is the sum of reactions 1 and 2, at one temperature |

## Which energy when? {#sec:p3-table-energies}

Two questions choose the letter: what goes through the wall, and what is held constant?

| The vessel | Look at | What it does by itself |
| --- | --- | --- |
| nothing goes through, no heat and no work | $S$ | it rises |
| rigid and closed, in a bath of one temperature | $A$ | it falls |
| under a constant pressure, in a bath of one temperature | $G$ | it falls |

The other two do not choose a direction. They count heat: $\Delta U$ is the heat in a rigid vessel, and $\Delta H$ is the heat under a constant pressure, if there is no other work. The table "Which tool when?" of @sec:cou-which-tool begins with your question and not with the vessel.

## Heats and entropies at 298.15 K and 1 bar {#sec:p3-table-values}

The values are the key values of CODATA [@cox1989], and diamond is from a bulletin of the USGS [@robie1995].

| Substance | $\Delta_\mathrm{f}H^\circ$, kJ/mol | $S^\circ$, J/(mol K) |
| --- | --: | --: |
| $\ce{H2}$, gas | 0 | 130.680 ± 0.003 |
| $\ce{N2}$, gas | 0 | 191.609 ± 0.004 |
| $\ce{O2}$, gas | 0 | 205.152 ± 0.005 |
| $\ce{C}$, graphite | 0 | 5.74 ± 0.10 |
| $\ce{C}$, diamond | 1.9 | 2.38 ± 0.20 |
| $\ce{H2O}$, liquid | −285.830 ± 0.040 | 69.95 ± 0.03 |
| $\ce{H2O}$, gas | −241.826 ± 0.040 | 188.835 ± 0.010 |
| $\ce{NH3}$, gas | −45.94 ± 0.35 | 192.77 ± 0.05 |
| $\ce{CO}$, gas | −110.53 ± 0.17 | 197.660 ± 0.004 |
| $\ce{CO2}$, gas | −393.51 ± 0.13 | 213.785 ± 0.010 |

The tables of JANAF have −45.898 for ammonia [@janaf1998]. Chapter 13 takes them from the first line to the last. A sum with one number from each table carries an error that nobody sees.

## An energy as a factor {#sec:p3-table-factor}

At 25 °C $RT$ is 2.479 kJ/mol. A change of $\Delta G^\circ$ by the energy on top changes $K$ by the factor below it.

| Energy, kJ/mol | 1 | 1.72 | 5.71 | 10 | 11.4 | 50 |
| --- | --: | --: | --: | --: | --: | --: |
| factor at 25 °C | 1.5 | 2 | 10 | 56 | 100 | $5.7 \times 10^8$ |

So an uncertainty of 1 kJ/mol in a table of heats is a factor of 1.5 in the constant. The hotter it is, the less a kilojoule counts: at 1000 K it is a factor of 1.13.

## Water {#sec:p3-table-water}

| Quantity | Value |
| --- | --- |
| heat of melting at 0 °C [@osborne1939] | 6.01 kJ/mol, 333.5 J/g |
| from liquid to vapour at 25 °C, and at 100 °C | 44.0 and 40.65 kJ/mol |
| heat capacity of the liquid | 75.3 J/(mol K), 4.18 J/(g K) |
| constant of freezing $K_\mathrm{f}$ (@eq:osm-freezing) | 1.86 K kg/mol |
| triple point | 273.16 K, 0.0061 bar |

The pressure of the vapour in balance with the liquid is from the WebBook of NIST [@nistvapour2026].

| Temperature, °C | 0 | 20 | 25 | 40 | 50 | 80 | 100 | 120 | 150 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| pressure, bar | 0.0061 | 0.0234 | 0.0317 | 0.0739 | 0.124 | 0.474 | 1.01 | 1.99 | 4.76 |

## Where the border between liquid and gas ends {#sec:p3-table-critical}

The critical points are from the WebBook [@nistgas2026]. The acentric factor follows from the pressure of boiling at $0.7\,T_\mathrm{c}$, as in @sec:fug-one-curve. The equation of Peng and Robinson needs these three numbers and no other.

| Gas | $T_\mathrm{c}$, K | $p_\mathrm{c}$, bar | $\omega$ |
| --- | --: | --: | --: |
| $\ce{H2}$ | 33.15 | 12.96 | −0.219 |
| $\ce{N2}$ | 126.19 | 33.96 | 0.0372 |
| $\ce{CO2}$ | 304.13 | 73.77 | 0.2239 |
| $\ce{NH3}$ | 405.56 | 113.63 | 0.256 |
| $\ce{H2O}$ | 647.10 | 220.64 | |

## The ammonia reaction {#sec:p3-table-ammonia}

$\ce{N2 + 3H2 <=> 2NH3}$, from the JANAF tables [@janaf1998]. The last column shows what comes out if you hold the heat of 25 °C constant all the way.

| $t$, °C | $\Delta H^\circ$, kJ/mol | $\Delta S^\circ$, J/(mol K) | $K$ | $K$ with constant $\Delta H^\circ$ |
| --: | --: | --: | --: | --: |
| 25 | −91.80 | −198.1 | $5.4 \times 10^5$ | $5.4 \times 10^5$ |
| 300 | −101.99 | −222.9 | $4.5 \times 10^{-3}$ | $1.04 \times 10^{-2}$ |
| 350 | −103.37 | −225.2 | $8.0 \times 10^{-4}$ | $2.2 \times 10^{-3}$ |
| 400 | −104.62 | −227.1 | $1.80 \times 10^{-4}$ | $6.0 \times 10^{-4}$ |
| 450 | −105.74 | −228.7 | $4.90 \times 10^{-5}$ | $1.92 \times 10^{-4}$ |
| 500 | −106.75 | −230.1 | $1.56 \times 10^{-5}$ | $7.1 \times 10^{-5}$ |

The next table has the percent of ammonia at balance, for one part of nitrogen to three of hydrogen. The first number of each pair is for ideal gases, the second for real ones with the equation of Peng and Robinson. No number was fitted to the ammonia mixture.

| Pressure, atm | 350 °C | 400 °C | 450 °C | 500 °C | 550 °C |
| --: | --- | --- | --- | --- | --- |
| 10 | 7.9, 7.9 | 4.1, 4.1 | 2.2, 2.2 | 1.3, 1.3 | 0.8, 0.8 |
| 30 | 18.5, 18.9 | 10.6, 10.7 | 6.1, 6.2 | 3.6, 3.7 | 2.2, 2.3 |
| 50 | 25.7, 26.4 | 15.7, 16.1 | 9.4, 9.7 | 5.8, 5.9 | 3.6, 3.7 |
| 100 | 37.0, 38.9 | 24.9, 26.1 | 16.2, 16.9 | 10.4, 10.8 | 6.8, 7.0 |
| 200 | 48.8, 53.3 | 36.1, 39.1 | 25.5, 27.5 | 17.7, 18.9 | 12.1, 12.9 |
| 300 | 55.4, 62.2 | 43.0, 48.0 | 32.0, 35.4 | 23.1, 25.4 | 16.4, 17.9 |

These are computed numbers. The measured ones go up to 100 atmospheres [@larson1923], and @lab:sqz-ammonia-1923 compares them. Above that the last digit is there only to let you check your own work.

## The water-gas reaction {#sec:p3-table-water-gas}

$\ce{CO + H2O <=> CO2 + H2}$, from the JANAF tables [@janaf1998]. The last line is the share of the carbon monoxide that reacts when you start with equal amounts of the two gases on the left.

| $T$, K | 298.15 | 500 | 700 | 900 | 1000 | 1100 | 1300 | 1500 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| $\Delta G^\circ$, kJ/mol | −28.64 | −20.47 | −13.07 | −6.25 | −3.02 | 0.11 | 6.11 | 11.83 |
| $K$ | $1.04 \times 10^5$ | 138 | 9.4 | 2.31 | 1.44 | 0.99 | 0.57 | 0.39 |
| share | 0.997 | 0.921 | 0.754 | 0.603 | 0.545 | 0.499 | 0.430 | 0.384 |

## Oxides {#sec:p3-table-oxides}

$\Delta G^\circ$ in kJ/mol, each time for *one mole of oxygen*, from the bulletin of the USGS [@robie1995]. This is the map of @sec:cou-same-mole in numbers. In one column, the metal with the more negative number takes the oxygen from the other, as long as nothing leaves as a gas. So read the numbers and not the order of the rows: tin has the lower number at 600 K, and iron has it at 1000 K. Where a cell is empty, the bulletin has no value for this solid.

| One mole of $\ce{O2}$ turns into | 298 K | 600 K | 1000 K | 1200 K | 1400 K |
| --- | --: | --: | --: | --: | --: |
| 2 $\ce{Cu2O}$ | −295.6 | −249.8 | −191.0 | −162.4 | −132.4 |
| 2 $\ce{PbO}$ | −377.8 | −318.6 | −238.0 | | |
| 2/3 $\ce{Fe2O3}$ | −496.3 | −442.4 | −375.2 | −342.1 | −309.2 |
| 2 $\ce{Fe_{0.947}O}$ | −489.8 | −449.2 | −398.0 | −371.8 | −345.6 |
| $\ce{SnO2}$ | −515.8 | −452.3 | −367.3 | −325.9 | −285.1 |
| 2 $\ce{ZnO}$ | −640.8 | −580.4 | −495.4 | −448.4 | −366.8 |
| 2/3 $\ce{Al2O3}$ | −1054.9 | −991.5 | −907.7 | −863.5 | −819.7 |
| 2 $\ce{MgO}$ | −1138.6 | −1073.4 | −986.6 | −940.4 | −887.8 |
| 2 $\ce{CO}$, from carbon | −274.2 | −328.4 | −399.8 | −434.6 | −469.2 |
| $\ce{CO2}$, from carbon | −394.4 | −395.2 | −395.9 | −396.1 | −396.2 |

The two lines of carbon stand apart. The one of $\ce{CO}$ is the only one in the table that falls by much, and the whole story of iron and zinc hangs on this (@sec:cou-two-gases).

## People and what they did {#sec:p3-table-people}

The stories and their sources are in the notes of the chapter. We have read about some of these people in later works and not in their own papers, and the notes say where this is so.

| Who | What | Chapter |
| --- | --- | --: |
| Daniel Fahrenheit | 1724: a scale with zero in a mixture of salt and ice | 1, 11 |
| Count Rumford | 1798: heat without end from the boring of cannons | 2 |
| William Henry | 1803: gases in water | 10 |
| Sadi Carnot | 1824: the best engine between two baths | 4 |
| Émile Clapeyron | 1834: the slope of the line of boiling | 9 |
| Robert Mayer | 1842: warms water by shaking | 2 |
| William Thomson, Lord Kelvin | 1848: an absolute scale; 1851: the second law; a year later: heating with an engine that runs backward | 1, 4 |
| James Thomson | 1849: pressure must lower the melting point of ice | 9 |
| James Joule | 1850: falling weights and warm water, one number | 2 |
| Rudolf Clausius | 1850: the second law; the function in the equation of Clapeyron | 4, 9 |
| James Clerk Maxwell | *Theory of Heat*: one small tile, four relations | 6 |
| Thomas Andrews | 1869: carbon dioxide over mercury, and the end of the border | 8 |
| Johannes van der Waals | 1873: one equation for gas and liquid | 8 |
| Josiah Willard Gibbs | 1875 to 1878: the potential, the rule of phases, the condition of balance | 6, 7, 9, 12 |
| Wilhelm Pfeffer | 1877: a thin skin in a clay cell, and the pressure on it | 11 |
| Louis Cailletet, Raoul Pictet | 1877: oxygen as a mist and as a liquid, on two ways in one month | 8 |
| François-Marie Raoult | 1880s: how far a solution freezes lower; 1887: the pressure over it | 10, 11 |
| Jacobus van 't Hoff | 1885 to 1887: a dissolved substance follows the law of the gases | 11, 13 |
| Svante Arrhenius | 1887: the ions are free before the current flows | 11 |
| Jan von Zawidzki | 1900: the pressure of each partner over a mixture | 10 |
| Fritz Haber, Robert le Rossignol | from 1904, and from 1908: the balance of ammonia, then ammonia under pressure | 13 |
| Gilbert Lewis | 1907: the activity | 10 |
| Nathan Osborne and co-workers | 1913: the density of 24 mixtures of alcohol and water | 7 |
| Harmon Morse | 1914: the pressure of sugar water, in cells that did not crack | 11 |
| H. C. Dickinson | 1915: the heat of a burning powder, for all other laboratories | 3 |
| Alfred Larson, R. L. Dodge | 1923: percent of ammonia behind a hot tube | 13 |
| Linus Pauling | 1935: counts the ways in which the hydrogens of ice can lie | 5 |
| William Giauque | 1936, with John Stout: the entropy of ice, from 15 K up | 5 |
| Ralph Fowler, Edward Guggenheim | 1939: the word "zeroth" | 1 |
| Harold Ellingham | 1944: the lines of many oxides on one map | 14 |
| Donald Wagman and co-workers | 1945: tables of $K$ for the gases from coal | 12 |
| George Furukawa, Robert McCoskey, Gerard King | 1951: the heat capacity of benzoic acid, down to the cold | 5 |

These are men from Europe and North America. That says who could work in a laboratory then, and whose names the books have kept. It does not say who can do it.
