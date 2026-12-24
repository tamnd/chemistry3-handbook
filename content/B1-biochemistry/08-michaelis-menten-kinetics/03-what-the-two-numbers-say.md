---
title: What the two numbers say
---

You have two numbers, 16.4 mmol/L and 0.764 mmol/(L min). Are they large? Is invertase a fast enzyme? The table of 1913 cannot tell, and it is worth seeing why.

## Acts in a second {#sec:mmk-acts}

The highest rate depends on how much enzyme is in the tube. Take twice as much, and $r_\mathrm{max}$ is twice as large. So it is a number about the *tube*. For a number about the *enzyme* you have to divide by the amount of enzyme.

::: definition def:mmk-turnover-number (Turnover number) {lean="none: a definition"}
The **turnover number** $k_\mathrm{cat}$ is the number of substrate molecules that one pocket turns into product in one second when it is always full:
$$ k_\mathrm{cat} = \frac{r_\mathrm{max}}{[\mathrm{E}]_0}. $$ {#eq:mmk-turnover}
:::

Its unit is 1/s, and $1/k_\mathrm{cat}$ is the time for one act. Nobody in 1913 knew how many molecules of enzyme were in the pinch from the yeast. So the old table gives $K_\mathrm{M}$, and it gives no $k_\mathrm{cat}$.

::: example ex:mmk-turnover (From a rate to a time)
A solution holds 0.50 µmol/L of an enzyme with one pocket. Its highest rate is 0.30 mmol/(L min). (Both numbers are invented.) How long does one act take?

*Solution.* First the units: 0.30 mmol/(L min) is 300 µmol/L in 60 s, that is, 5.0 µmol/(L s). Then
$$ k_\mathrm{cat} = \frac{\qty{5.0}{\micro mol/(L s)}}{\qty{0.50}{\micro mol/L}} = \qty{10}{1/s}, $$
and one act takes 0.1 s.

*Check.* In one second a litre makes 5 µmol of product and has 0.5 µmol of pockets. Ten acts for each pocket. It fits.
:::

Now you can compare. @fig:mmk-acts shows how far apart enzymes are. One act of chymotrypsin on a certain test substance takes seven seconds. Carbonic anhydrase, which turns the CO₂ of your blood into hydrogen carbonate and back, does 400,000 in *one* second [@wikipediamichaelismenten2026]. And the common enzyme? Half of all enzymes in a large collection make fewer than about ten acts in a second, and half of them more [@milo2015e]. The famous ones in the books are the record holders.

::: figure fig:mmk-acts {fig=b1-08-acts-in-a-second width=0.97}
Acts in a second for full pockets, on a scale of powers of ten. A bar stands for a range, and a black dot for the middle of a large collection. The values depend on the substrate, the pH and the temperature [@wikipediamichaelismenten2026; @milo2015e; @switala2002].
:::

## How often does a meeting count? {#sec:mmk-meeting}

What about the thin end, where the pockets are empty and the enzyme works at the slope $r_\mathrm{max}/K_\mathrm{M}$? Put @eq:mmk-turnover into @eq:mmk-low-end:
$$ r = \frac{k_\mathrm{cat}}{K_\mathrm{M}}\,[\mathrm{E}]_0\,[\mathrm{S}] \qquad \text{for } [\mathrm{S}] \ll K_\mathrm{M}. $$ {#eq:mmk-thin}

This looks like the rate of a meeting of two molecules, E and S, with $k_\mathrm{cat}/K_\mathrm{M}$ as the rate constant. And so it is. Put in what $K_\mathrm{M}$ is made of:
$$ \frac{k_\mathrm{cat}}{K_\mathrm{M}} = k_1 \times \frac{k_\mathrm{cat}}{k_{-1} + k_\mathrm{cat}}. $$ {#eq:mmk-share-of-meetings}
The first factor says how often a substrate finds the pocket. The second one says which share of the guests goes out as product. The others leave as they came.

So there is a ceiling. Even if *every* guest is turned into product, $k_\mathrm{cat}/K_\mathrm{M}$ cannot be larger than $k_1$, and $k_1$ cannot be larger than the number of meetings in water. For a small molecule and a protein this is about $10^9$ L/(mol s) [@milo2015e]. @fig:mmk-speed-limit shows six enzymes with this line above them.

::: figure fig:mmk-speed-limit {fig=b1-08-speed-limit width=0.97}
The two constants of six enzymes, $K_\mathrm{M}$ to the right and $k_\mathrm{cat}$ upwards, both in powers of ten [@wikipediamichaelismenten2026]. Along a slanted line $k_\mathrm{cat}/K_\mathrm{M}$ is the same. In the shaded corner an enzyme would act more often than it meets a substrate.
:::

| Enzyme (substrates differ) | $K_\mathrm{M}$, mol/L | $k_\mathrm{cat}$, 1/s | $k_\mathrm{cat}/K_\mathrm{M}$, L/(mol s) |
| ------------------- | ------------ | ------------ | ------------ |
| chymotrypsin | $1.5 \times 10^{-2}$ | 0.14 | 9.3 |
| pepsin | $3.0 \times 10^{-4}$ | 0.50 | $1.7 \times 10^3$ |
| an enzyme that loads tRNA | $9.0 \times 10^{-4}$ | 7.6 | $8.4 \times 10^3$ |
| ribonuclease | $7.9 \times 10^{-3}$ | 790 | $1.0 \times 10^5$ |
| carbonic anhydrase | $2.6 \times 10^{-2}$ | 400,000 | $1.5 \times 10^7$ |
| fumarase | $5.0 \times 10^{-6}$ | 800 | $1.6 \times 10^8$ |

Table: Two constants and their ratio for six enzymes, from a collection [@wikipediamichaelismenten2026]. We have not opened the papers behind it.

Compare the last two lines. Carbonic anhydrase makes 500 times more acts in a second than fumarase when both are full. In a thin solution fumarase is the better one, by a factor of ten, because its pocket catches nearly every guest. *Which of the two is faster? The question has no answer before you say how much substrate there is.*

## Two substrates in one tube {#sec:mmk-two-substrates}

An enzyme often has a choice. Two similar molecules A and B are in the same water, and both fit the pocket. Which one goes first? You might look at $k_\mathrm{cat}$, or at $K_\mathrm{M}$. Neither is right.

::: theorem thm:mmk-two-substrates (The choice between two substrates) {lean="none: one division, given here"}
One enzyme works on two substrates A and B that compete for the same pocket. Then at every moment
$$ \frac{r_\mathrm{A}}{r_\mathrm{B}} = \frac{(k_\mathrm{cat}/K_\mathrm{M})_\mathrm{A}}{(k_\mathrm{cat}/K_\mathrm{M})_\mathrm{B}} \cdot \frac{[\mathrm{A}]}{[\mathrm{B}]}, $$ {#eq:mmk-choice}
whether the pockets are nearly empty or nearly full.
:::

::: derivation der:mmk-two-substrates (Why the empty pockets cancel) {lean="none: one division"}
The balance of @der:mmk-law holds for each substrate by itself. For A it says that the full pockets are $[\mathrm{E}][\mathrm{A}]/K_\mathrm{M,A}$, with $[\mathrm{E}]$ for the empty ones. So $r_\mathrm{A} = (k_\mathrm{cat}/K_\mathrm{M})_\mathrm{A}[\mathrm{E}][\mathrm{A}]$, and the same goes for B. Both substrates draw on *the same* empty pockets. Divide the two rates, and $[\mathrm{E}]$ falls out.
:::

::: example ex:mmk-two-substrates (Which one goes first?)
For substrate A the ratio $k_\mathrm{cat}/K_\mathrm{M}$ is $10^6$ L/(mol s), and for B it is $10^4$. (Invented.) Both are there at 1 mmol/L. How do the rates compare? What if there is 100 times more B?

*Solution.* At equal amounts A goes 100 times faster. With 100 times more B the two rates are equal.

*Check.* No $K_\mathrm{M}$ by itself was needed. In a thick solution B would fill some pockets, but it would take them away from A and from B alike.
:::

::: figure fig:mmk-two-in-one {fig=b1-08-two-substrates-one-seat width=0.97}
Two substrates in one tube, as in the example (computed, with $K_\mathrm{M}$ = 1 mmol/L and 1000 acts in a second for A, 0.1 mmol/L and 1 act for B). *Left:* the pockets at one moment. *Right:* what is left of each. When one percent of A is left, B has lost less than five percent.
:::

Look at the pockets in the figure. At that moment B sits in ten of the twelve, and A in one. Whoever counts the seats would bet on B. But the one A is gone after a thousandth of a second and the next one comes, while each B stays for a second.

This is how an enzyme "chooses", although it chooses nothing. Seats are taken by chance, and one kind of guest is turned into product more often for each time that it meets an empty pocket. A cell has thousands of substances in the same water, and this ratio keeps their reactions apart.

::: figure fig:mmk-check-better {fig=b1-08-check-better-enzyme width=0.97}
For the check below. Equal amounts of two enzymes that work on the same substrate (invented).
:::

::: check chk:what-the-two-numbers-say
1. Which enzyme in @fig:mmk-check-better would you take for a thin solution, 0.1 mmol/L, and which for 20 mmol/L? Read both constants from the graph.
2. An enzyme has $k_\mathrm{cat}$ = 500 1/s. How long does one act take? How much product can 1 nmol of it make in a minute?
3. An enzyme has $k_\mathrm{cat}/K_\mathrm{M} = 3 \times 10^8$ L/(mol s). Would a change in the pocket that makes $k_\mathrm{cat}$ a hundred times larger help it in a thin solution?
4. Why do we have no $k_\mathrm{cat}$ for the invertase of 1913?
:::
