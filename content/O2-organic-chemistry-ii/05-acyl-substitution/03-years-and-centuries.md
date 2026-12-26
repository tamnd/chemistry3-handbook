---
title: Years and Centuries
---

"More patient" is a word. A number would be better. Is the amide twice as patient as the ester, or a hundred times?

In 1978 two chemists in California, Mabey and Mill, collected what had been measured about the breakdown of organic substances in water. They wrote down how fast each one comes apart at 25 °C and pH 7 [@mabey1978]. The act is always the same. Water, or one of its ions, is the partner, and the neighbour group leaves.

::: definition def:acy-ester-hydrolysis (Hydrolysis of an ester) {lean="none: a definition, with nothing to prove"}
The **hydrolysis of an ester** is the acyl substitution in which a water molecule or a hydroxide ion takes the place of the alcohol part. It gives a carboxylic acid, or its ion, and an alcohol.
:::

*Hydrolysis* means "to loosen with water". An amide has a hydrolysis too. It gives the acid and an amine, or ammonia.

## The clock of 1978 {#sec:acy-clock}

Now open the two answers that you wrote down in "Predict".

::: figure fig:acy-half-lives {fig=o2-05-half-lives-on-a-line width=1}
How long until half is gone, in water of pH 7 at 25 °C, after the tables of [@mabey1978]. Each large step on the line is a factor of ten. The amides were measured hot, at 75 °C, and their numbers were carried down to 25 °C by calculation.
:::

Ethyl acetate: two years. Acetamide: almost four thousand years. The two molecules differ only in the neighbour of the C=O: oxygen with an ethyl group in one, nitrogen with two hydrogen atoms in the other. This makes a factor of two thousand. If you wrote "days" and "years", you are in good company. The amide is far beyond what a person can wait for.

Nobody has waited that long. How does one measure four thousand years? One measures at a higher temperature, where all goes faster, and one does so at several temperatures. Then one extends the line of Arrhenius down to 25 °C (@sec:fas-arrhenius-line). So the number for the amides is an extrapolation. Do not trust its second digit.

The amides in a chain are more patient still. In N-methylacetamide there is a carbon chain on both sides of the link, as in wool, and the table gives 38,000 years.

And the tablet? Aspirin is not in the table, but its cousin is. Phenyl acetate has the same link, C=O, oxygen, ring, and half of it is gone in 38 days. The ring takes a part of the pair, and it leaves well: that was the forecast of @sec:acy-witness. For aspirin itself we give no number, because our table has none. But you see now why tablets are kept dry. The water does the cutting.

::: example ex:acy-two-years (From a constant to a time)
*The table gives $k_\mathrm{h} = \qty{1.1e-8}{1/s}$ for ethyl acetate and \qty{5.55e-12}{1/s} for acetamide. When is half of each gone?*

*Before you compute.* A second is a short time for these molecules. The constant is the part that reacts in one second. One hundred-millionth in a second: how many seconds has a year? About thirty million. So expect years for the first one.

*The half-life.* At a fixed pH the reaction is of the first order (@def:fas-half-life):

$$ t_{1/2} = \frac{\ln 2}{k_\mathrm{h}} = \frac{\qty{0.693}{}}{\qty{1.1e-8}{1/s}} = \qty{6.3e7}{s} $$

A year has \qty{3.16e7}{s}. So this is 2.0 years.

*The amide.* $0.693/(\qty{5.55e-12}{1/s}) = \qty{1.25e11}{s}$, and this is 3,960 years. The table prints 3,950. The authors had more digits than they printed.

*Check.* After two half-lives, four years, a quarter of the ester is left. After ten, 20 years, it is one part in a thousand. "Half-life of two years" does not mean "gone after four".
:::

::: example ex:acy-ratio (How many times?)
*How many times faster is ethyl acetate than acetamide?*

*Divide the constants.* $\qty{1.1e-8}{1/s} / \qty{5.55e-12}{1/s} = 1980$.

*What it means.* While half of the ester goes, the amide loses one bond in about 2,900. Two years pass and you would hardly find the loss.
:::

One neighbour made a factor of 2,000. Can we also do something on the other side of the C=O?

::: example ex:acy-chlorine-helps (A pull from the other side)
*Methyl chloroacetate has one chlorine atom on the carbon atom beside the C=O. Methyl dichloroacetate has two. Their constants at pH 7 are \qty{1.4e-5}{1/s} and \qty{3.0e-4}{1/s}. Compare them with ethyl acetate.*

*Forecast.* Chlorine pulls electrons along the chain (@def:whe-inductive-effect). The carbon atom of the C=O gets poorer. A partner comes more easily, so both should be faster.

*Divide.* $1.4 \times 10^{-5} / 1.1 \times 10^{-8} = 1270$, and $3.0 \times 10^{-4} / 1.1 \times 10^{-8} = 27{,}000$. The half-lives are 14 hours and 38 minutes.

*Take care.* Two things have changed at once, the chlorine and the alcohol part, which is methyl here and ethyl there. The table has an answer to this worry: with hydroxide, methyl acetate is less than twice as fast as ethyl acetate. So nearly all of the factor comes from the chlorine.
:::

A chlorine atom that is two bonds away from the C=O makes more than a thousand. So the poor carbon atom is not a phrase. You can turn it up, and the clock runs faster.

## Three partners, one rate {#sec:acy-three-constants}

"At pH 7", says the table. Why does it need to say that?

Because there are three partners in every glass of water. There is the water molecule itself, there are a few hydroxide ions, and there are a few protons, which sit on the C=O and make it poorer. Each one has its own way, and all three ways are open at the same time. The rates of ways that are open side by side add up.

::: derivation der:acy-half-life-at-ph (One constant out of three)
*What we want.* The constant $k_\mathrm{h}$ at a given pH, and from it the half-life.

*Three ways.* With acid the rate is $k_\mathrm{A}[\ce{H+}][\text{ester}]$, with water it is $k_\mathrm{N}[\text{ester}]$, and with hydroxide $k_\mathrm{B}[\ce{OH-}][\text{ester}]$. The letters stand for acid, neutral and base. (In this chapter $k_\mathrm{B}$ has nothing to do with Boltzmann.)

*Add them.* The ester is in each of the three, so take it out:

$$ \text{rate} = \left( k_\mathrm{A}[\ce{H+}] + k_\mathrm{N} + k_\mathrm{B}[\ce{OH-}] \right) [\text{ester}] $$

*Fix the pH.* In a buffer $[\ce{H+}]$ and $[\ce{OH-}]$ do not change while the ester reacts. Then the bracket is one number:

$$ k_\mathrm{h} = k_\mathrm{A}[\ce{H+}] + k_\mathrm{N} + k_\mathrm{B}[\ce{OH-}] $$ {#eq:acy-three-ways}

*Bring in the pH.* At 25 °C the two ions multiply to $10^{-14}$ (@eq:pro-kw), so $[\ce{H+}] = 10^{-\mathrm{pH}}$ and $[\ce{OH-}] = 10^{\mathrm{pH}-14}$ in mol/L.

*Test it with ethyl acetate.* The table has $k_\mathrm{A} = \qty{1.1e-4}{L/(mol.s)}$, $k_\mathrm{N} = \qty{1.5e-10}{1/s}$ and $k_\mathrm{B} = \qty{0.11}{L/(mol.s)}$. At pH 7 the three parts are $1.1 \times 10^{-11}$, $1.5 \times 10^{-10}$ and $1.1 \times 10^{-8}$ per second. The sum is \qty{1.1e-8}{1/s}, the number of the first example.
:::

Look at the three parts once more. At pH 7 the hydroxide does almost all of the work, 99 %, and yet there is only one hydroxide ion for 500 million water molecules. It is that much better as a partner.

## What pH 7 hides {#sec:acy-what-seven-hides}

Move the pH by one unit. The part of the hydroxide goes up or down by ten, and the part of the acid goes the other way. In a drawing with powers of ten on both sides, each part is a straight line. The sum follows whichever line is highest.

::: figure fig:acy-acid-water-base {fig=o2-05-acid-water-base width=1}
The constant of ethyl acetate and of phenyl acetate against the pH, from the three constants in [@mabey1978]. The left arm belongs to the acid and the right arm to the hydroxide. Phenyl acetate has a flat floor between them, where water does the work.
:::

The curve in @fig:acy-acid-water-base is a V. For ethyl acetate the bottom is near pH 5.5, and there the half-life is 26 years. At pH 7 it is two years, at pH 9 one week, at pH 12 ten minutes. On the other side it is one week at pH 2.

So "ethyl acetate lives for two years in water" is not wrong. It is only half a sentence. A lake with pH 8 and a lemon with pH 2 would not agree with it.

In @fig:acy-half-life-at-ph you move the pH yourself. Find the pH at which acetamide would be half gone within one human life, if there is one.

::: figure fig:acy-half-life-at-ph {fig=o2-05-half-life-at-ph width=1 interactive=half-life-at-ph}
The half-life of an ester and an amide at a pH that you choose, at 25 °C. The two bars run on a line of nearly twelve powers of ten, from a minute to a million years. The amide was measured hot, and its numbers are extrapolated. From the rounded constants it comes out at 3,960 years at pH 7, where the table prints 3,950.
:::

## A low valley or a high pass? {#sec:acy-high-pass}

An amide waits for thousands of years. So its valley must lie low, and the pieces must lie higher up? It sounds right, and it is wrong.

Biochemists have measured how much Gibbs energy is set free when water opens a link in a protein. It is 8 to 16 kJ/mol [@wikipediapeptide2026]. The pieces lie *lower* than the chain. The wool in your drawer could go downhill at every moment, in every link.

::: figure fig:acy-high-pass {fig=o2-05-stable-and-downhill width=1}
A protein link and its pieces. The end is lower than the start, and still nothing happens, because the pass between them is so high. The step down is measured, the height of the pass is drawn for the eye.
:::

It does not go, because the pass is high. Two different questions hide in the word "stable": *Where is the valley?* and *How high is the pass?* The first one is about how far, the second one about how fast (@sec:hil-far-and-fast). Your body lives between the two. Its proteins hold for as long as you need them, and when a protein is no longer wanted, an enzyme lowers the pass and the link opens within a moment.

::: check chk:acy-read-the-line
1. Read @fig:acy-check-line. How long is the half-life of A, of B and of C, each with its unit?
2. Which one is an amide, which one is the ester of a phenol, and which one is an ester with chlorine in its acid part?
3. A substance has the three parts $2 \times 10^{-9}$, $3 \times 10^{-8}$ and $1 \times 10^{-9}$ per second at pH 7, for acid, water and base. What happens to its half-life when the pH goes from 7 to 8? Guess before you add.
4. "This amide is stable, so its hydrolysis goes uphill." What is mixed up here?
:::

::: figure fig:acy-check-line {fig=o2-05-check-read-the-line width=1}
For questions 1 and 2. A line of powers of ten with three marks. The unit is one second at the left end.
:::
