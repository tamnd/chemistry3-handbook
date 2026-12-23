---
title: Tables
---

These are the formulas and the numbers that come back in more than one chapter. Each formula has the condition under which it holds, and each number has its temperature. If another book gives you another constant, look first at the equation that it belongs to. A rate can be counted for one or for two molecules, and that is a factor of two.

## The orders in one view {#sec:p4-table-orders}

One substance fades with $-\mathrm{d}c/\mathrm{d}t = kc^n$, and it starts with $c_0$.

| Order | What is left | Half-life | $k\,c_0^{\,n-1}$ times the half-life | Second half-life over the first | Unit of $k$ |
| --- | --- | --- | --: | --: | --- |
| 0 | $c_0 - kt$ | $c_0/(2k)$ | 0.5 | 0.5 | mol/(L s) |
| 1/2 | $(\sqrt{c_0} - kt/2)^2$ | $0.586\sqrt{c_0}/k$ | 0.586 | 0.707 | (mol/L)$^{1/2}$/s |
| 1 | $c_0\,\mathrm{e}^{-kt}$ | $\ln 2/k$ | 0.693 | 1 | 1/s |
| 3/2 | $c_0/(1 + kt\sqrt{c_0}/2)^2$ | $0.828/(k\sqrt{c_0})$ | 0.828 | 1.41 | (L/mol)$^{1/2}$/s |
| 2 | $c_0/(1 + kc_0t)$ | $1/(kc_0)$ | 1 | 2 | L/(mol s) |
| 3 | $c_0/\sqrt{1 + 2kc_0^2t}$ | $3/(2kc_0^2)$ | 1.5 | 4 | L²/(mol² s) |

The second half-life goes from a half to a quarter. Its ratio to the first one is $2^{n-1}$ for every order, so two halves tell the order (@eq:fad-order-from-halves). Orders below one have an end, and the others only fade.

## The formulas and when they hold {#sec:p4-table-formulas}

Read the last column first. The summaries of the chapters have more formulas than this table.

| Formula | Number | It holds when |
| ------------------------------ | -------------- | ------------------------------ |
| $r = \frac{1}{V}\frac{\mathrm{d}\xi}{\mathrm{d}t}$ | @eq:rat-rate | one equation, and a mixture that is the same everywhere |
| $\frac{S_\infty - S}{S_\infty - S_0} = \frac{\xi_\infty - \xi}{\xi_\infty}$ | @eq:rat-linear-signal | the signal is a sum, one equation, a known end |
| $c^{1-n} = c_0^{1-n} + (n-1)kt$ | @eq:fad-any-order | one substance fades, $n \ne 1$, one A in the equation |
| $k' = k[\ce{B}]_0^{\,m}$ | @eq:fad-k-prime | B in large excess |
| $\ln\frac{[\ce{B}]}{[\ce{A}]} = \ln\frac{[\ce{B}]_0}{[\ce{A}]_0} + kDt$ | @eq:fad-two-partners | order one in each, one for one, $D = [\ce{B}]_0 - [\ce{A}]_0$ is not zero |
| $x(t) = E - A\,\mathrm{e}^{-kt}$ | @eq:hon-free-end | order one, a signal that is a sum |
| $u_z^2 = \alpha^2 u_a^2 + \beta^2 u_b^2 + 2\alpha\beta\,r\,u_a u_b$ | @eq:hon-tied-numbers | fixed factors; here $r$ is a correlation |
| $r = k\,[\mathrm{A}][\mathrm{B}]$ | @eq:ste-rate-of-a-step | *one elementary step*, and partners spread at random |
| $\mathrm{d}c_i/\mathrm{d}t = \sum_j \nu_{ij} r_j$ | @eq:ste-equations-from-steps | constant volume, and the list of steps is complete |
| $k_1/k_{-1} = K$ | @eq:ste-k-from-two-rates | one step, one temperature, $K$ with concentrations |
| $k = A\,\mathrm{e}^{-E_\mathrm{a}/(RT)}$ | @eq:war-arrhenius | the same step decides, over a range that is not too long |
| $E_\mathrm{a} = RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T}$ | @eq:war-measured-slope | always; it is a definition |
| $E_\mathrm{a} = \Delta H^\circ + E_2$ | @eq:war-composite | a fast balance in front of the slow step |
| stock = flow × mean stay | @eq:nev-stock | a long time, or a flow that changes little during one stay |
| $k = \frac{k_1k_2}{k_{-1} + k_2}$ | @eq:nev-whole | the hidden one is small beside A, and the beginning is over |
| $k_\text{all} = \sigma\bar v_\mathrm{r}N_\mathrm{A}$ | @eq:hit-k-all | a gas in which each touch counts and nothing pulls |
| $k = \sigma\bar v_\mathrm{r}N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}$ | @eq:hit-line-of-centres | hard balls with a threshold, in balance |
| $k = \kappa\frac{k_\mathrm{B}T}{h}(c^\circ)^{1-m}\mathrm{e}^{\Delta S^\ddagger/R}\mathrm{e}^{-\Delta H^\ddagger/RT}$ | @eq:pas-eyring | the top is in balance with the valley; no tunnel; $\kappa$ for those who come back |
| $\Delta G^\ddagger = RT\ln\frac{k_\mathrm{B}T}{h\,k}$ | @eq:pas-height | one step, one molecule, $\kappa = 1$ |
| $E_\mathrm{a} = \Delta H^\ddagger + RT$ | @eq:pas-link | one molecule, or any step in solution |
| $\frac{1}{k} = \frac{1}{k_\infty} + \frac{1}{k_0[\mathrm{M}]}$ | @eq:alo-lindemann | all hot molecules are alike, and they are not |
| $N_\mathrm{c} = r/r_\mathrm{i}$ | @eq:whl-chain-length | a chain in a steady state |
| $k' = k_0 + k_\mathrm{c}[\mathrm{C}]$ | @eq:hel-ways-add | the ways do not disturb each other |
| $r_0 = \frac{r_\mathrm{max}[\mathrm{S}]_0}{K_\mathrm{M} + [\mathrm{S}]_0}$ | @eq:hel-briggs-haldane | little enzyme, the first moment over, still the start |
| $\theta = \frac{Kp}{1 + Kp}$ | @eq:hel-theta | equal places, one guest each, guests do not feel each other |
| $k_\mathrm{D} = 8RT/(3\eta)$ | @eq:cro-limit | two balls of one size without charges, each touch counts |
| $1/k = 1/k_\mathrm{D} + 1/k_\mathrm{act}$ | @eq:cro-way-and-act | in a liquid, with a steady stream |
| $\lg(k/k_0) = 1.02\,z_\mathrm{A}z_\mathrm{B}\sqrt I/(1 + \sqrt I)$ | @eq:cro-salt | water at 25 °C, $I$ up to about 0.1 mol/L |
| $1/\tau = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}$ | @eq:jum-relaxation | $\ce{A + B <=> C}$, a small push, concentrations at the new rest |
| $\mathrm{d}G/\mathrm{d}t < 0$ | @eq:osc-only-down | closed vessel, constant temperature and pressure, something reacts |
| $x = k_4[\ce{H2O2}]/(k_3[\ce{I-}])$ | @eq:clo-x | the fork of the clock with two partners |

## Rules for a list of steps {#sec:p4-table-rules}

- An elementary step has the order that its picture shows. One molecule makes order one, and two that meet make order two.
- The rate of change of a substance is a sum over all steps: its number in the step times the rate of the step.
- At equilibrium each step runs forward as often as back, one by one. In a closed ring of steps the constants are not all free (@eq:ste-ring).
- In a steady state the hidden substance is made as fast as it is used up. This needs some time to begin, and it needs a hidden substance that stays only a short time, so that there is little of it beside A.
- A list that gives another law than the measured one is dead. A list that gives the right law is not proved.

## Ten degrees more {#sec:p4-table-ten-degrees}

The table has the factor of $k$ from @eq:war-factor.

| $E_\mathrm{a}$, kJ/mol | 0 to 10 °C | 25 to 35 °C | 200 to 210 °C |
| --: | --: | --: | --: |
| 30 | 1.59 | 1.48 | 1.17 |
| 53 | 2.28 | 2.00 | 1.32 |
| 80 | 3.47 | 2.85 | 1.52 |
| 103 | 4.96 | 3.85 | 1.72 |
| 170 | 14.1 | 9.3 | 2.45 |

A factor of 2 from 25 to 35 °C needs 52.9 kJ/mol, and a factor of 3 needs 83.9. "Ten degrees make it twice as fast" is a rule for this one height, near this one temperature.

## From a time to a height {#sec:p4-table-heights}

For one molecule over one pass at 25 °C, with $k_\mathrm{B}T/h = 6.21 \times 10^{12}$ per second and $\kappa = 1$ (@eq:pas-height). The time is the mean wait $1/k$. If you know the half-life and not the mean wait, add 0.9 kJ/mol to the height that stands under this time.

| Mean wait | 1 ns | 1 ms | 1 s | 1 hour | 1 day | 1 year | the age of the Earth |
| --- | --: | --: | --: | --: | --: | --: | --: |
| height, kJ/mol | 21.7 | 55.9 | 73.0 | 93.3 | 101.2 | 115.8 | 171.0 |

A factor of 2 in the constant is 1.72 kJ/mol, and a factor of 10 is 5.71.

## How fast at most? {#sec:p4-table-limits}

All values are for 25 °C.

| Where | Limit | How we know it |
| --- | --- | --- |
| two small molecules in a gas, each meeting counts | about $1.7 \times 10^{11}$ L/(mol s) | computed for nitrogen (@eq:hit-k-all) |
| two partners in water | $7.4 \times 10^{9}$ L/(mol s) | computed (@eq:cro-limit) |
| $\ce{H+}$ with $\ce{OH-}$ in water | $1.4 \times 10^{11}$ L/(mol s) | measured [@eigen1967] |
| one molecule over a pass without height | $6.21 \times 10^{12}$ per second | computed (@sec:pas-the-number) |

A constant above its limit is not a discovery. First look at the units, and then at the charges.

## The gas of 1921 {#sec:p4-table-n2o5}

$\ce{N2O5}$ comes back in nine of the fifteen chapters. All values are for $\ce{N2O5 -> 2NO2 + 1/2O2}$, from the paper of Daniels and Johnston [@daniels1921], and the fits are ours.

| What | Value |
| --- | --- |
| run 26, at 55 °C | 44.17 kPa at the start, $k$ = 0.0900 per minute = $1.50 \times 10^{-3}$ per second |
| slope from six temperatures, equal weights | 103.1 ± 0.5 kJ/mol |
| slope from the five temperatures of the gas | 103.6 ± 1.0 kJ/mol, with $\ln(A\,\mathrm{s})$ = 31.5 ± 0.4 |

The sixth temperature is 0 °C, and there the pentoxide was a solid. Each chapter says which of the two slopes it takes.

## Which method for which time? {#sec:p4-table-methods}

| What happens in | You can use | It begins with | The clock is | Read |
| --- | --- | --- | --- | --- |
| days and more | closed vessels in a bath, one opened after the other | warmth | a calendar | @sec:the-iodide-of-1899 |
| minutes and hours | a scale, a gauge, a colour | mixing | a clock on the wall | @sec:from-a-signal-to-an-amount |
| seconds | a film of the cup | mixing | the pictures of the film | @sec:the-cup-on-the-scale |
| down to about 1 ms | a stream, or a stream that stops | mixing | a length, or a sensor | @sec:jum-stream-is-the-clock |
| down to about a microsecond | a small push on a mixture at rest | a jump of temperature, pressure or field | electronics | @sec:jum-three-pushes |
| down to microseconds | two lamps | a flash | the delay of the second lamp | @sec:jum-two-flashes |
| down to about 10 fs | two flashes of a laser and a mirror | a flash | a way of light | @sec:jum-longer-way |

The limits are rounded. Each instrument also hides something, and its dead time is the first thing to ask for (@sec:jum-dead-time).

## People and what they did {#sec:p4-table-people}

The stories and their sources are in the notes of the chapters. Of some of these people we have read only a title, a summary or what others wrote about them. The notes say where this is so.

| Who | What | Chapter |
| --- | --- | --: |
| Ludwig Wilhelmy | 1850: cane sugar in water with an acid, and the first law of a rate that we name | 1, 2 |
| Svante Arrhenius | 1889: a small part of the sugar is "active", and warmth makes this part larger | 5 |
| Max Bodenstein | 1899: hydrogen iodide on both ways; 1907, with Samuel Lind: the strange law of hydrogen bromide | 4, 10 |
| C. S. Hudson | 1907: acid, base and water in one sum | 11 |
| David Chapman, L. K. Underhill | 1913: for something hidden the gain is equal to the loss; Max Bodenstein wrote it in the same year | 6 |
| Leonor Michaelis, Maud Menten | 1913: an enzyme that is full | 11 |
| Max Trautz, William Lewis | 1916 and 1918: rate constants from the sizes of molecules | 7 |
| Marian Smoluchowski | 1918, after his death: a stream to a ball, the speed limit in a liquid | 12 |
| Jens Anton Christiansen | 1919: asks where the hydrogen atom goes, and finds the wheel | 10 |
| Farrington Daniels, Elmer Johnston | 1921: the pressure over $\ce{N2O5}$, all readings printed | 1, 3, 5 |
| Alfred Lotka | 1910 and 1920: equations that swing | 14 |
| William Bray | 1921: hydrogen peroxide and iodate, a reaction that swings in one solution | 14 |
| Frederick Lindemann | 1922: a molecule gets its energy from a hit and waits | 9 |
| Hamilton Hartridge, Francis Roughton | 1923: a length is a time | 13 |
| G. E. Briggs, J. B. S. Haldane | 1925: the same curve of the enzyme without a fast balance | 11 |
| E. A. Guggenheim | 1926: a constant without the end of the run | 3 |
| Cyril Hinshelwood | 1926: many springs; 1929: a book on the kinetics of gases | 9, 10, 11 |
| O. K. Rice, Herman Ramsperger, Louis Kassel | 1927 and 1928: energy that wanders in a molecule | 9 |
| Richard Tolman | 1920: what a slope means; 1930, with Ramsperger: a table that made no sense to them | 5, 9 |
| James Franck, Eugene Rabinowitch | 1934: two partners in a cage | 12 |
| Henry Eyring, Meredith Evans, Michael Polanyi | 1935: counting at the pass | 8 |
| Hendrik Kramers | 1940: those who come back | 8 |
| Ronald Norrish, George Porter | 1949: one flash makes, the second looks | 13 |
| Harold Johnston | around 1950, with Mills: why the numbers of 1930 fitted nothing | 9 |
| Boris Belousov, Anatol Zhabotinsky | from 1951, and from 1961: a mixture that goes back and forth | 14 |
| Manfred Eigen | 1954: a small push, and water in 36 microseconds | 12, 13 |
| Richard Field, Endre Körös, Richard Noyes | 1972: the steps of this mixture; 1974, Field and Noyes: a model with a limit cycle | 14 |
| Ahmed Zewail | a bond that opens, seen with flashes of light; the Nobel Prize of 1999 | 13 |

Nearly all of them are men from Europe and North America. That says who could work in a laboratory then, and whose names the books have kept. It does not say who can do it.
