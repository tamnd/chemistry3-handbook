---
title: Summary
---

An enzyme makes product only while its pocket is full. The law of Michaelis and Menten counts the full pockets, and its two numbers say how much substrate fills half of them and how fast they work (@fig:mmk-summary).

::: figure fig:mmk-summary {fig=b1-08-summary-two-numbers width=1}
The chapter on one card: the pockets, the curve with its two lines, the two numbers with what they say, and the four places where the law ends.
:::

- *Up means full.* The height of the curve is the share of the pockets that are full (@fig:mmk-seats, @thm:mmk-law).
- *Half at $K_\mathrm{M}$.* $K_\mathrm{M}$ is an amount of substrate and not a speed (@def:mmk-michaelis-constant).
- *Multiples.* At 1, 4 and 9 times $K_\mathrm{M}$ the enzyme has 50, 80 and 90 percent of its highest rate (@ex:mmk-multiples).
- *Two lines.* In a thin solution the rate follows the substrate, in a thick one it stands still (@sec:mmk-two-lines).
- *The table of 1913.* 29 samples give 16.4 ± 1.2 mmol/L and 0.764 ± 0.028 mmol/(L min), once the products are in the pocket (@ex:mmk-fit-1913).
- *Misses speak.* If the misses of a fit have an order, something is missing in the law (@fig:mmk-bend-early).
- *Errors come as a pair.* A larger $K_\mathrm{M}$ can hide behind a larger $r_\mathrm{max}$ (@fig:mmk-valley).
- *Fit the curve.* A line of one over the rate makes the worst dot the strongest one (@sec:mmk-straight-line).
- *Acts in a second.* $k_\mathrm{cat}$ is about 10 for a common enzyme, and it goes from less than 1 to a million (@sec:mmk-acts).
- *Two substrates.* Which one goes first is decided by $k_\mathrm{cat}/K_\mathrm{M}$ and the amounts (@thm:mmk-two-substrates). This ratio has a ceiling near $10^9$ L/(mol s).
- *In a cell* an enzyme near its full rate lets its substrate pile up (@ex:mmk-traffic-jam).
- *Four ends of the law:* much enzyme, the first milliseconds, several seats, a dying enzyme (@sec:when-the-law-fails).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $r = r_\mathrm{max}[\mathrm{S}]/(K_\mathrm{M} + [\mathrm{S}])$ | @eq:mmk-law | much more substrate than enzyme, at the start, in a steady state |
| $r \approx (r_\mathrm{max}/K_\mathrm{M})[\mathrm{S}]$ | @eq:mmk-low-end | $[\mathrm{S}]$ much smaller than $K_\mathrm{M}$ |
| $K_\mathrm{M}$ becomes $K_\mathrm{M}(1 + a[\mathrm{P}])$ | @eq:mmk-with-products | the products take the seat of the substrate, in equal amounts |
| the formula for a whole run | @eq:mmk-integrated | the enzyme does not die |
| $k_\mathrm{cat} = r_\mathrm{max}/[\mathrm{E}]_0$ | @eq:mmk-turnover | all enzyme molecules work |
| $r_\mathrm{A}/r_\mathrm{B}$ from $k_\mathrm{cat}/K_\mathrm{M}$ | @eq:mmk-choice | A and B in the same tube, for the same pocket |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $a$ | brake of the products, L/mmol | @sec:mmk-products |
| $[\mathrm{E}]_0$ | all the enzyme, with full and empty pockets, mol/L | @der:mmk-law |
| $f$ | share of the pockets that are full, from 0 to 1 | @eq:mmk-full-share |
| $k_1$, $k_{-1}$ | rate constants of coming in, L/(mol s), and of leaving unchanged, 1/s | @fig:mmk-scheme |
| $k_\mathrm{cat}$ | turnover number, 1/s | @def:mmk-turnover-number |
| $K_\mathrm{M}$ | Michaelis constant, mmol/L | @def:mmk-michaelis-constant |
| $P$ | product that has been made, mmol/L | @sec:mmk-every-sample |
| $r$, $r_\mathrm{max}$ | rate and highest rate, mmol/(L min) | @thm:mmk-law |
| $\tau$ | the first moment, s | @eq:mmk-first-moment |
| $x$ | substrate as a multiple of $K_\mathrm{M}$; in @lab:mmk-invertase-1913 the share that was split | @sec:mmk-multiples |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What does the height of the curve tell you about the pockets? (@sec:why-more-stops-helping)
2. How much substrate, in multiples of $K_\mathrm{M}$, gives 80 percent? (@sec:why-more-stops-helping)
3. Why did the simple law not fit the runs of 1913? (@sec:the-table-of-1913)
4. Which run tells you $r_\mathrm{max}$, and which ones tell you $K_\mathrm{M}$? (@sec:the-table-of-1913)
5. Two substrates are in one tube. Which number says which one goes first? (@sec:what-the-two-numbers-say)
6. How do you find out that an enzyme dies during a run? (@sec:when-the-law-fails)
