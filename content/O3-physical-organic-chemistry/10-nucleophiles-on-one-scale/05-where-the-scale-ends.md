---
title: Where the Scale Ends
---

A tool that never says "do not use me here" is a dangerous tool. This one has four such places.

## No line passes the ceiling {#sec:may-ceiling}

Take 80 % ethanol with chloride in it, and the hottest cation of our family, $E = 5.47$. The equation says $\lg k = 0.60 \times 18.47 = 11.1$ for chloride. (The slope is an estimate, so read this as "ten or more".) But two partners cannot react more often than they meet, and in water they meet some $7 \times 10^{9}$ times per second at 1 mol/L (@ex:cro-limit-in-water). So what does the cation do?

::: law law:may-ceiling (The ceiling) {evidence=lab:may-two-numbers lean="none: a limit from P4, read off from measured rates here"}
No constant of two partners in a liquid is larger than the limit of diffusion $k_\mathrm{dif}$ of this liquid. Where @eq:may gives more, the lines bend and end at the ceiling.
:::

::: figure fig:may-ceiling {fig=o3-10-ceiling-of-diffusion width=1}
Eleven measured constants of one partner, DABCO in acetonitrile, read from a picture in the paper of 2012 [@mayr2012]. Up to about $\lg k = 8$ they follow the straight line of the equation. Then they bend, and they end near 9.8.
:::

DABCO is an amine with three arms that are tied together at both ends, so its nitrogen atoms are open on one side. (It is a solid that burns easily, it is harmful to swallow, and it damages the eyes [@pubchem2026].) With the hottest cation of @fig:may-ceiling the straight line would give $\lg k = 15.7$. The measured value is 9.8. The equation is wrong by a factor of nearly a million there, and it does not blush.

You can repair a good part of this. Each partner must first come near and then react, and the two waiting times add up (@law:cro-way-and-act):
$$ \frac{1}{k} = \frac{1}{10^{\,s_\mathrm{N}(N+E)}} + \frac{1}{k_\mathrm{dif}}. $$ {#eq:may-with-ceiling}
In @fig:may-ceiling this is the thin curve. Near the bend it lies above the points by a factor of two to three. So the repair is a good one, but not a perfect one.

## Who is fast is not choosy, but when? {#sec:may-choosy}

Now we can settle the quarrel of Section 10.2. The second person said that quick partners are less choosy. Let one cation choose between two partners, and count how much it prefers the better one.

::: figure fig:may-choosy {fig=o3-10-fast-means-not-choosy width=1}
How many times faster 4-methylphenoxide is than chloride, both in water, for calm and hot cations. The curve is computed with @eq:may-with-ceiling and $k_\mathrm{dif} = 7.4 \times 10^{9}$ L/(mol s).
:::

(4-Methylphenol, the acid of this ion, is toxic and burns the skin [@pubchem2026].) For calm cations the ratio changes slowly, from about 190 at $E = -9.45$ to 63 at $E = 0$. That is the small difference of the slopes, while chloride itself becomes about half a million times as fast. Then, between $E = 0$ and $E = 5.47$, it falls to 4. The better partner has reached the ceiling and cannot get any faster, and the poorer one catches up. For a still hotter cation the two are equal. (The line of chloride rests on one reference cation, so the 190 and the 63 are rough. The end of the curve is not: the ceiling sets it.)

So here is the answer to "Predict". It depends on who the other partner is. Among partners of *one kind* choice A is nearly right over most of the scale, because their lines are nearly parallel. The amines and the ions of this chapter have slopes of 0.55 to 0.70, and the alkenes 0.90 to 1.09. Between the two kinds it fails. In Section 10.2 ten thousand times for styrene became about 230 times for propan-1-amine, and there the quicker partner was the less choosy one, as choice B says. At the upper end choice B is right for all kinds, for a simple reason: whoever takes everybody at the first meeting cannot choose. Choice C has a grain of truth that we have not looked at yet. It is next.

## A strong base is not a quick partner {#sec:may-basic}

A base gives a pair to a proton, and a nucleophile gives it to a carbon atom. That sounds like nearly the same thing. If it were, a table of p$K_\mathrm{a}$ would be enough, and nobody would need $N$. Which plot would show it?

::: figure fig:may-basic {fig=o3-10-basic-against-nucleophilic width=1}
Ten partners in water: $N$ against the p$K_\mathrm{a}$ of the acid that belongs to each one. If both numbers measured the same thing, the points would lie on one rising line.
:::

The points lie in a cloud [@mayrdatabase2026; @iupac2026; @reich2024]. Look at three places in it. (Hydroxide burns skin and eyes, and so do ammonia, the amines and 4-methylphenol. Ammonia is toxic to breathe, the amines catch fire easily, and propan-2-amine and 2,2,2-trifluoroethanol are toxic when swallowed [@pubchem2026].)

- *Hydroxide and 4-methylphenoxide.* Hydroxide is the stronger base by nearly four units. But with the cation of $E = -5.53$ it is the slower partner, 1000 against 67,000 L/(mol s). Its small oxygen atom sits in a tight coat of water.
- *Three amines.* The numbers of the ammonium ions are 10.7, 10.6 and 10.7. (The middle one is called *uncertain* in the source.) As bases nobody can tell them apart. As nucleophiles they have 13.33, 12.00 and 10.48.
- *The halides.* Chloride and bromide are hopeless bases in water, and they still have $N$ above 10.

What is different in the three amines? A proton is tiny. A carbon atom comes with everything that hangs on it.

::: figure fig:may-crowd {fig=o3-10-crowded-partner-leaves-the-line width=1}
Three amines with one, two and three carbon neighbours beside the nitrogen atom. For a proton there is room at each of them. For the carbon atom of a cation, with its two rings, the last door is narrow.
:::

With the cation of $E = -5.53$, propan-1-amine has 23,000 L/(mol s) and 2-methylpropan-2-amine 1700. The crowd costs a factor of 14. This cost is *inside* the $N$ of the amine, for doors like those of our family. For a cation with a narrower door it would be larger, and the equation could not know it. That was the grain of truth in choice C. The database says it in plain words: the equation has no steric effects in it, and one should not use it for bulky partners [@mayrdatabase2026].

::: remark {title="Quick to come, quick to go"}
The number $N$ says how fast a bond is made. It does not say how firm the bond is. DABCO and DMAP in acetonitrile show it. With the same cation DABCO is about 1000 times as fast, but its bond is weaker: the constant of the balance is more than a hundred times *smaller* [@mayr2012]. So a good nucleophile can be a good leaving group as well. "How soon?" and "how firmly?" are two questions, and $N$ answers the first one only.
:::

## How far off may it be? {#sec:may-error}

A foretold constant without an error is half a number. The group is open about it. For the reference cations the miss is mostly less than a factor of 2. For two partners that both come from outside the reference sets, one has to expect a factor of 10 to 100 [@mayrdatabase2026].

::: figure fig:may-factor {fig=o3-10-factor-of-the-estimate width=1}
Thirteen constants, foretold and measured, for two groups of partners and one cation of a different family [@mayr2012]. The middle line is a perfect hit. The two bands are a factor of 10 and of 100.
:::

In @fig:may-factor the worst miss is a factor of 4.2. That is better than the promise. But thirteen friendly points are no licence.

Is a factor of 100 a disaster? For a synthesis it could be. For our question of the two bottles it often does not matter.

::: example ex:may-errors (What a factor of 100 does to an answer)
*The cation with $E = -4.72$ has a foretold half-life of 15 milliseconds in 80 % ethanol. What is left of this answer if the constant is wrong by a factor of 100?*

*Solution.* The half-life lies between $15/100 = 0.15$ milliseconds and $15 \times 100 = 1500$ milliseconds. For a hand that pours, all of these are "at once".

*Check.* Now take a pair with 19 hours (@ex:may-minus-five). The same factor makes 12 minutes or 80 days of it. Here the drawer does change, and you would have to measure.
:::

So ask how near your number is to the border of a drawer, and only then trust it. On a scale of forty powers of ten, two are little. Between two solvents for a synthesis, two are everything.

::: figure fig:may-check-trust {fig=o3-10-check-trust-or-not width=1}
Five questions to the equation, for @chk:may-trust.
:::

::: check chk:may-trust
1. For which questions in @fig:may-check-trust would you trust the answer, for which only the power of ten, and for which not at all? Give a reason each time.
2. The equation gives $\lg k = 12.4$ for a pair in water. What do you write down?
3. A hot cation reacts with two partners at the same rate. Does this mean that they have the same $N$?
4. Which of the ten partners in @fig:may-basic would you take to show a friend that basic and nucleophilic are two things? Why this one?
:::
