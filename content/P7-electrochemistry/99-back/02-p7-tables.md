---
title: Tables
---

These are the formulas and the numbers that come back in more than one chapter. Each formula has the condition under which it holds. Unless a line says something else, the temperature is 25 °C and the solvent is water.

## The formulas and when they hold {#sec:p7-table-formulas}

Read the last column first. The summaries of the chapters have more formulas than this table.

**The liquid and its ions**

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $\Lambda = \kappa/c$ | @eq:mob-molar | always, with the part of the water taken off |
| $\Lambda^\circ = \sum\nu_\mathrm{B}\lambda^\circ_\mathrm{B}$ | @eq:mob-sum | endlessly thin solutions |
| $\lambda_\mathrm{B} = \lvert z_\mathrm{B}\rvert F u_\mathrm{B}$ | @eq:mob-lambda | always |
| $D_\mathrm{B} = u_\mathrm{B}RT/(\lvert z_\mathrm{B}\rvert F)$ | @eq:mob-einstein | thin solutions |
| $\lambda_\mathrm{D} = \sqrt{\varepsilon_\mathrm{r}\varepsilon_0RT/(2F^2\rho I_m)}$ | @eq:com-length | always, as a definition |
| $\lg\gamma_\pm = -A\,\lvert z_+z_-\rvert\sqrt{I_m}$ | @eq:com-limiting-salt | up to about 0.005 mol/kg |

**The voltage at rest**

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $\tilde\mu_\mathrm{B} = \mu_\mathrm{B} + z_\mathrm{B}F\varphi$ | @eq:sit-sum | always, as the split of one sum into two names |
| $\tilde\mu_\mathrm{B}^{\,1} = \tilde\mu_\mathrm{B}^{\,2}$ | @eq:sit-equal | at rest, for a particle that can cross |
| $\varphi_2 - \varphi_1 = (t_- - t_+)\frac{RT}{F}\ln\frac{c_2}{c_1}$ | @eq:sit-junction | one salt with ions of one charge, no current |
| $E = E^\circ - \frac{RT}{zF}\ln\frac{a_\text{red}}{a_\text{ox}}$ | @eq:nst-one-electrode | one half reaction, quick both ways, at rest |
| $\Delta S = zF\,\frac{\partial E}{\partial T}$ | @eq:ent-slope | the cell is at rest, constant pressure and composition |
| $E_\mathrm{tn} = -\frac{\Delta H}{zF}$ | @eq:ent-thermoneutral | one reaction, with one $z$ |
| $\Delta\varphi = \frac{RT}{F}\operatorname{arsinh}\frac{z_\mathrm{X}c_\mathrm{X}}{2c}$ | @eq:wal-donnan | single charges, both small ions at rest, thin, neutral inside |
| $E_\mathrm{abs} = \frac{\Delta_\mathrm{f}G(\mathrm{H}) + \Delta_\mathrm{ion}G + \alpha}{F}$ | @eq:abs-cycle | the electron waits at rest just outside the water |

**The current**

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $I = C\,v$ | @eq:lay-scan | after a few times $RC$, no reaction |
| $j = j_0[\mathrm{e}^{(1-\alpha)F\eta/RT} - \mathrm{e}^{-\alpha F\eta/RT}]$ | @eq:btv-butler-volmer | one step, one electron, good supply |
| $R_\mathrm{ct} = RT/(Fj_0)$ | @eq:btv-resistance | below about 30 mV for $\alpha = 0.5$ |
| $\lvert\eta\rvert = b\,\lg(\lvert j\rvert/j_0)$ | @eq:btv-tafel | above about 80 mV, good supply |
| $j = zFc^*\sqrt{D/(\pi t)}$ | @eq:way-cottrell | flat, still, much extra salt, empty at the metal |
| $j_\mathrm{lim} = zFDc^*/\delta$ | @eq:way-limit | steady, with a still layer |
| $1/j = 1/j_\mathrm{k} + 1/j_\mathrm{lim}$ | @eq:way-two-waits | far from rest, $j$ in proportion to $c$ at the metal |
| $j_\mathrm{p} = 0.4463\,zFc^*\sqrt{zFvD/(RT)}$ | @eq:duk-peak | fast, flat, still, much extra salt, two dissolved forms |
| $Z = R_\mathrm{s} + \frac{R_\mathrm{ct}}{1+\mathrm{i}\omega R_\mathrm{ct}C_\mathrm{d}}$ | @eq:imp-circle | a small wave, one step, one smooth layer, partners always at hand |

**The rust and the boxes**

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $\lg\frac{j_\mathrm{corr}}{j^\ast} = \frac{A_2 - A_1}{b_1 + b_2}$ | @eq:pou-crossing | two straight lines, the same area for both |
| $d = \frac{j_\mathrm{corr}Mt}{zF\rho}$ | @eq:pou-loss | the metal goes evenly |
| $w = zFE/\sum M$ | @eq:pwr-energy | the cell works so slowly that nothing is lost |
| $U = E - \eta_\text{step} - IR - \eta_\text{way}$ | @eq:pwr-three-losses | the cell gives current; all losses positive |

The most common mistake with this table is to take a formula of the second group for a cell of the third. The law of Nernst speaks of an electrode at rest. When a current flows, it gives the place from which the overpotential counts.

## The volts of heat {#sec:p7-table-volts-of-heat}

The first line is $RT/F$ and the second one $(RT/F)\ln 10$, for one electron or for an ion with one charge. With two charges take half.

| Temperature | 0 °C | 18 °C | 25 °C | 37 °C | 60 °C | 90 °C |
| --- | --: | --: | --: | --: | --: | --: |
| $RT/F$, mV | 23.54 | 25.09 | 25.69 | 26.73 | 28.71 | 31.29 |
| for a factor of ten, mV | 54.20 | 57.77 | 59.16 | 61.54 | 66.10 | 72.06 |

Three more bridges between volts and the rest of chemistry:

- 0.1 V moves one mole of single charges over 9.65 kJ.
- 1 mV is 4 percent of an activity, for one electron.
- 1 mV for each kelvin is an entropy of 96.5 J/(K mol), for one electron.

## The cloud in water {#sec:p7-table-cloud}

For a salt of two ions with one charge each. The lengths are from @eq:com-length, and the last line is the cloud beside a sheet without charge @eq:lay-cloud-capacitance.

| Molality, mol/kg | 0.0001 | 0.001 | 0.01 | 0.1 | 1 |
| --- | --: | --: | --: | --: | --: |
| Debye length, nm | 30.4 | 9.6 | 3.0 | 0.96 | 0.30 |
| capacitance of the cloud, µF/cm² | 2.3 | 7.2 | 23 | 72 | 228 |

The last column is there for the size only. At 1 mol/kg the cloud is thinner than an ion, and the theory no longer holds.

## One electron at an electrode {#sec:p7-table-one-electron}

The current over the exchange current for $\alpha = 0.5$, with a good supply. The three lines are @eq:btv-butler-volmer, @eq:btv-small and @eq:btv-tafel.

| Overpotential, mV | 5 | 10 | 20 | 50 | 100 | 200 |
| --- | --: | --: | --: | --: | --: | --: |
| the whole equation | 0.195 | 0.392 | 0.798 | 2.27 | 6.86 | 49.0 |
| the straight line for small steps | 0.195 | 0.389 | 0.778 | 1.95 | 3.89 | 7.78 |
| the line of Tafel | 1.10 | 1.22 | 1.48 | 2.65 | 7.00 | 49.0 |

One of the two short forms is always near the whole curve, except between about 30 and 80 mV. There you need all of it.

## The walk to an electrode {#sec:p7-table-walk}

A partner with 1 mmol/L and $D = 7.0\times10^{-10}$ m²/s gives one electron. The voltage steps so far that all of it reacts at the metal @eq:way-cottrell.

| Time after the step, s | 0.01 | 0.1 | 1 | 10 | 100 |
| --- | --: | --: | --: | --: | --: |
| current density, µA/cm² | 1440 | 455 | 144 | 45.5 | 14.4 |
| layer $\sqrt{\pi Dt}$, µm | 4.7 | 14.8 | 46.9 | 148 | 469 |

In a real beaker the last column is too small. After some tens of seconds the liquid moves by itself, and the current stays above the law (@sec:way-too-late).

## Many zeros, one scale {#sec:p7-table-zeros}

A potential needs its zero beside it. Add the number of the last column to change a potential against this electrode into one against the standard hydrogen electrode @eq:sit-ruler.

| Measured against | Read | Add, V |
| ---------------------------------------------- | -------------------- | ---------------- |
| the standard hydrogen electrode | @sec:sit-agreement | 0 |
| silver chloride on silver, saturated potassium chloride | @sec:sit-rulers | +0.197 |
| calomel, saturated potassium chloride | @sec:sit-calomel | +0.244 |
| copper in saturated copper sulfate, as for a pipe in soil | @sec:pou-too-much | about +0.31 |
| an electron at rest just outside the water | @sec:abs-three-steps | −4.44 ± 0.02 |

The numbers of the middle three hold for full solutions at 25 °C, and a junction can add some millivolts to them.

## Which method for which question? {#sec:p7-table-methods}

| You want to know | You can use | It fails when | Read |
| ---------------------------- | ---------------------------- | ---------------------------- | ------------------ |
| how many ions there are, or how fast they walk | the conductance, with a voltage that swings | many kinds of ions share the current | @sec:mob-why-a-wave |
| an activity, a Gibbs energy | the voltage at rest | the electrode is slow, or a second reaction joins | @sec:nst-one-step |
| an entropy, a heat | the voltage at rest at several temperatures | the voltage creeps while you warm the cell | @sec:ent-how-sure |
| how fast an electron crosses | the line of Tafel, or a small wave | the way or a resistance bends the line | @sec:btv-far-out, @sec:imp-read-the-circle |
| how fast a partner walks | the current after a step, or a disc that turns | the liquid moves by itself, or the skin still fills | @sec:way-straight-line, @sec:way-disc |
| if the product comes back unharmed | the curve with two peaks | the scan is too fast for the electron or the resistance too large | @sec:duk-tell-apart |
| which part of a cell is slow | the impedance at many frequencies | the cell changes during the reading | @sec:imp-which-part |
| if a metal can rust at all | the map of Pourbaix | the question is how fast | @sec:pou-silent |
| how fast it rusts | two bent lines, or a balance and a year | the loss sits in a few deep holes | @sec:pou-weigh-or-measure |

## People and what they did {#sec:p7-table-people}

| Who | What | Read |
| ---------------------------------- | ---------------------------------------- | -------------- |
| Theodor Grotthuss | 1806, a chain that passes hydrogen along | Chapter 1 |
| Friedrich Kohlrausch | years of salts, and the sum of single ions | Chapter 1 |
| Svante Arrhenius | 1887, a count of ions from a ratio of conductivities | Chapter 1 |
| Luigi Galvani and Alessandro Volta | the quarrel about the frog, and in 1800 the pile | Chapter 2 |
| Gilbert Lewis | 1907, the activity | Chapter 3 |
| Peter Debye and Erich Hückel | 1923, the cloud around an ion | Chapter 3 |
| Hermann von Helmholtz | 1853, two sheets of charge at a border | Chapter 4 |
| Louis Georges Gouy, David Chapman, Otto Stern | 1910, 1913 and 1924, the haze, and then both pictures in one | Chapter 4 |
| Walther Nernst | 1889, what ions do for a voltage | Chapter 5 |
| Roger Bates and Vincent Bower | 1954, the cell with hydrogen and silver chloride | Chapters 5 and 6 |
| Julius Tafel | 1905, the logarithm of the current | Chapter 7 |
| John Alfred Valentine Butler; Tibor Erdey-Grúz and Max Volmer | 1924 and 1930, the hill behind the logarithm | Chapter 7 |
| Frederick George Donnan | 1911, the balance with an ion that cannot cross | Chapter 8 |
| David Goldman; Alan Hodgkin and Bernard Katz | 1943 and 1949, a wall that several ions cross | Chapter 8 |
| Frederick Gardner Cottrell | 1903, the current after a step | Chapter 9 |
| Veniamin Grigorievich Levich | the disc that turns | Chapter 9 |
| J. E. B. Randles and A. Ševčík | 1948, the height of the peak | Chapter 10 |
| Emil Warburg | 1899, the walk of the partners in an alternating current | Chapter 11 |
| Marcel Pourbaix | the map of a metal in water | Chapter 12 |
| William Schwerdtfeger | 1971, pipes that lay in soil since 1960 | Chapter 12 |
| William Grove and Christian Friedrich Schönbein | about 1838, a current from hydrogen and oxygen | Chapter 13 |
| Stanley Whittingham, John Goodenough, Akira Yoshino | 1970s, 1980 and 1985, the lithium-ion cell | Chapter 13 |
| Sergio Trasatti | 1986, an electron at rest outside the water as the zero, and 4.44 V | Chapter 14 |

The stories and their sources are in the notes of the chapters. Of many of these people we have read only a title or what others wrote about them. The notes say where this is so.

Nearly all of them are men from Europe and North America. That says who could work in a laboratory then, and whose names the books have kept. It does not say who can do it.
