---
title: Charge appears, spreads or goes
---

Up to now each reaction got faster with more water. Model B says that this cannot be the rule for all. Here come its two risky rows.

## The rule {#sec:ipr-charge-types}

Do not ask whether a *reaction* is polar. Ask what happens to the charge on the way from the start to the pass.

::: law law:ipr-charge-types (Charge and solvent) {lean="none: a rule that was found in measurements"}
A solvent that holds charges well lowers whichever side has more charge, or has it more closely packed.

- *Charge appears* on the way up: the step gets much faster in such a solvent.
- *Charge spreads* over more atoms: the step gets a little slower.
- *Opposite charges come together*: the step gets much slower.
:::

These rules come from Hughes and Ingold [@wikipediasolventeffects2026], and P4 has them for three kinds of steps (@sec:cro-three-steps). @fig:ipr-four-charge-types has four kinds, each with an example.

::: figure fig:ipr-four-charge-types {fig=o3-11-four-charge-types width=1}
Four kinds of steps. The arrow on the right says what more ionising power does to the rate. A long arrow is a large effect.
:::

The first two rows both make charge from nothing. The second row is easy to miss: an amine and a halide meet, both without a charge, and on the pass one is getting positive and the other one negative. "SN2 dislikes polar solvents" is therefore a bad rule. It is true for a partner with a minus sign and false for a neutral one.

## When water slows {#sec:ipr-spreads}

Here is the answer to the question in Predict. A negative ion attacks a neutral molecule: hydroxide and 2-bromopropane. Sodium hydroxide burns skin and eyes badly [@pubchemsodiumhydroxide2026], so this too is a measurement from a laboratory.

::: figure fig:ipr-spread-likes-less-water {fig=o3-11-spread-charge-likes-less-water width=1}
2-Bromopropane at 55 °C in ethanol with water. Left: the substitution with hydroxide, in $10^{-4}$ L/(mol s). Right: the reaction with the solvent, in $10^{-5}$ per second [@cooper1948].
:::

With 0, 20 and 40 % water the constant of the substitution is 0.60, 0.49 and 0.30 (@fig:ipr-spread-likes-less-water). The same molecule reacts with the *solvent* 39 times as fast in the last mixture as in the first. One substance, one set of liquids, and two opposite answers. A place cannot do this. Model A is ruled out for the second time.

Look at the sizes, too. The fall is a factor of 2.0, or 1.9 kJ/mol. The rise is a factor of 39. That is the pattern of the law: *made* charge counts for much, and *spread* charge for little. In both states there is one full minus charge. On the pass it sits on two partners, and water grips it a little less tightly than on the small oxygen atom.

One warning belongs to this table. In ethanol a part of the hydroxide takes a proton from the alcohol. So the anion that attacks is a mixture of hydroxide and ethoxide, and this mixture changes with the share of water. That is a second reason for the small fall, and the three numbers cannot part it from the first one.

If your answer in Predict was "faster", you are in good company. The idea behind it is that a polar solvent is good for everything. @mis:ipr-polar-is-faster comes back to it.

## A field, and more than a field {#sec:ipr-more-than-field}

How could you foretell $Y$ without a clock? The first idea is the relative permittivity $\varepsilon$. It says how many times weaker two charges feel each other in the liquid than in empty space (@eq:cro-coulomb).

::: figure fig:ipr-field-of-a-solvent {fig=o3-11-field-of-a-solvent width=1}
The pull between two single charges at one distance, as a spring. The more the crowd turns, the weaker the spring. The numbers are relative permittivities [@wikipediapermittivity2026; @iapws2011].
:::

If this were the whole story, a list of permittivities would be a list of $Y$. Put your guess to the test with four liquids:

| Liquid | $\varepsilon$ | $Y$ | $Y$ foretold by a smooth line from ethanol to water |
| --- | --- | --- | --- |
| acetic acid | 6.25 | −1.64 | far lower than ethanol |
| ethanol | 24.3 | −2.03 | |
| methanol | 32.7 | −1.09 | a little higher than ethanol |
| water | 78.4 | 3.49 | |

::: figure fig:ipr-more-than-permittivity {fig=o3-11-more-than-permittivity width=1}
$Y$ [@wikipediagrunwaldwinstein2026] against the relative permittivity [@wikipediapermittivity2026; @iapws2011] for four liquids. No rising curve goes through all of them.
:::

Acetic acid ruins the plan (@fig:ipr-more-than-permittivity). Its permittivity is a quarter of that of ethanol, so the pull between two ions stays four times as strong in it. And still *tert*-butyl chloride opens two and a half times as fast in it. What does acetic acid have? A hydrogen atom that it offers eagerly. It takes hold of the chloride with a contact. That is the second of the two ways in @sec:ipr-who-pays, and $\varepsilon$ knows nothing about it.

So "polar" is not one property. $\varepsilon$ belongs to the crowd at a distance. Hydrogen bonds belong to the first neighbours. $Y$ has both in one number, mixed as the chloride ion of the judge likes it. A bromide or a large anion may need another mixture.

::: check chk:charge-appears-spreads-or-goes
1. In @fig:ipr-check-faster-or-slower four steps have an empty column. Fill it with "much faster", "a little slower" or "much slower" for more water in the alcohol.
2. A neutral amine and a neutral halide become a salt. You go from hexane to a polar solvent. Which direction, and is the effect large?
3. Why is the change with hydroxide only a factor of two, and the one with the solvent a factor of 39?
4. Two liquids have the same $\varepsilon$. What else would you ask about them before you foretell a rate?
:::

::: figure fig:ipr-check-faster-or-slower {fig=o3-11-check-faster-or-slower-in-water width=1}
For check question 1. Four steps and an empty column.
:::
