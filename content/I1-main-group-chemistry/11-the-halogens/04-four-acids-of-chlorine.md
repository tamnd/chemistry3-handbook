---
title: Four acids of chlorine
---

Chlorine makes four acids that differ in one thing only: the number of oxygen atoms. This is a rare gift. In most rows of substances two or three things change at the same time, and you never know which one did it. Here you can watch one atom at work.

## One more oxygen each time {#sec:hal-four-acids}

::: figure fig:hal-four-acids {fig=i1-11-four-acids width=1 interactive=four-acids}
Four molecules: $\ce{HClO}$, $\ce{HClO2}$, $\ce{HClO3}$, $\ce{HClO4}$. Chlorine is in the middle, and the hydrogen always sits on an oxygen. On the site you go from one to the next and turn them.
:::

Look at @fig:hal-four-acids and find the hydrogen. The formulas print it beside the chlorine or first of all. In the molecule it sits on an oxygen each time, and the chlorine sits behind this oxygen.

::: definition def:hal-oxoacid (Oxoacid) {lean="none: a definition, with nothing to prove"}
An **oxoacid** is an acid whose hydrogen atom sits on an oxygen, and this oxygen is bound to an atom of another element, the central atom. Oxygen atoms that are bound only to the central atom are the *bare* oxygens of the acid.
:::

| acid | name | bare oxygens | number of Cl | ion | name of the ion |
| --- | --- | --: | --: | --- | --- |
| $\ce{HClO}$ | hypochlorous acid | 0 | +1 | $\ce{ClO-}$ | hypochlorite |
| $\ce{HClO2}$ | chlorous acid | 1 | +3 | $\ce{ClO2-}$ | chlorite |
| $\ce{HClO3}$ | chloric acid | 2 | +5 | $\ce{ClO3-}$ | chlorate |
| $\ce{HClO4}$ | perchloric acid | 3 | +7 | $\ce{ClO4-}$ | perchlorate |

The names have a system. The ending *-ic* gives *-ate*, and *-ous* gives *-ite*. If there are more oxygens than in the *-ic* acid, *per-* stands in front. If there are fewer than in the *-ous* acid, it is *hypo-*. Bromine and iodine follow the same system, and so do sulfur, nitrogen and phosphorus.

**Shapes and numbers only.** The acids with more oxygen, and their salts, can cause fires and explosions. You will find nothing here on how to get them or what to do with them.

## Five powers of ten {#sec:hal-oxygen-counts}

How strong are they? The table of 1982 has Gibbs energies for the first two [@wagman1982]. From $\ce{HClO2}$ to its ions it is $17.2 - 5.9 = \qty{11.3}{kJ/mol}$, and one unit of $\mathrm{p}K_\mathrm{a}$ is worth 5.708, so $\mathrm{p}K_\mathrm{a} = 1.98$. In the same way $\ce{HClO}$ has 7.55. For the other two the table prints only the ions. In water, hardly any whole molecule is left to be counted. Estimates from other methods are about −3 for chloric acid and −10 or lower for perchloric acid [@wikipediachloricacid2026; @wikipediaperchloricacid2026].

So each new oxygen makes the acid about 100,000 times stronger. Is this a habit of chlorine? No. @fig:hal-strength-over-oxygen has the acids of seven elements.

::: figure fig:hal-strength-over-oxygen {fig=i1-11-strength-over-oxygen width=0.95}
Strength of oxoacids against the number of bare oxygens. The line is the rule, and the points are measured. A point below the line is stronger than the rule says. Data: [@wagman1982], and the two estimates of the text as open points.
:::

::: law law:hal-oxygen-and-strength (Count the bare oxygens) {lean="none: a rule of experience with exceptions"}
An oxoacid without a charge, with $n$ bare oxygens, has about
$$ \mathrm{p}K_\mathrm{a} \approx 8 - 5n. $$ {#eq:hal-oxygen-rule}
Each bare oxygen makes the acid stronger by about five powers of ten.
:::

This is a rule of thumb. In @fig:hal-strength-over-oxygen most acids lie within one or two units of the line, and the worst acid without a charge is off by three.

::: example ex:hal-count-bare (Three acids without a table)
*Phosphoric acid*, $\ce{H3PO4}$. The three hydrogens sit on three oxygens, so one oxygen is bare: $8 - 5 = 3$. Measured: 2.15.

*Nitric acid*, $\ce{HNO3}$. One hydrogen, so two bare oxygens: $8 - 10 = -2$. This is a strong acid, and the table has only its ions.

*Nitrous acid*, $\ce{HNO2}$. One bare oxygen: 3. Measured: 3.22.

Phosphoric acid has three hydrogens and nitric acid has one, and yet nitric acid is stronger. The number of hydrogens says how often an acid can give, and not how gladly it gives the first.
:::

## Where the charge goes {#sec:hal-charge-spreads}

Why does an oxygen help that does not even hold the proton? P2 gave you the question to ask: look at what stays behind (@sec:pro-stays-behind). When the proton leaves, a negative charge stays. In $\ce{ClO-}$ it has one oxygen to sit on. In $\ce{ClO4-}$ there are four, all equal, and each has a quarter of the work.

::: figure fig:hal-charge-spreads {fig=i1-11-charge-spreads width=0.95}
The same charge on one, two, three and four oxygen atoms. The shading shows an equal share for each oxygen. This is a drawing of the idea: a part of the charge also sits on chlorine.
:::

A charge that is spread out has a lower energy, because its parts push each other less. So the ion lies lower, and the step from the acid to the ion gets shorter. @fig:hal-charge-spreads has the picture. There is a second help. Each bare oxygen pulls electrons from the chlorine, and the chlorine pulls them from the $\ce{O-H}$ bond (@sec:pro-pull). Both point the same way. The count of bare oxygens does not tell you how much comes from which.

Compare this with the central atom. The acids $\ce{HClO}$, $\ce{HBrO}$ and $\ce{HIO}$ have 7.55, 8.58 and 10.62. From chlorine to iodine you lose three powers of ten. One oxygen more brings five. So here it matters more how many oxygens an atom has than which halogen it is.

## When the count fails {#sec:hal-rule-fails}

Look at the points of @fig:hal-strength-over-oxygen that lie far from the line.

- *The charge was there before.* The ion $\ce{HSO4-}$ has three bare oxygens, so the count says −7. It is at 1.99, nine units off. It has to send a positive proton away from an ion that is negative already. The rule is for acids without a charge.
- *The central atom is large and pulls weakly.* $\ce{HIO}$ is at 10.62, more than two units above the line, and $\ce{HIO3}$ at 0.81, nearly three above it.
- *The formula hides something.* What a table calls sulfurous acid, $\ce{H2SO3}$, is almost only $\ce{SO2}$ among water molecules. The number 1.77 is right for the bottle, but it does not belong to a molecule with two $\ce{OH}$ groups. For some acids of phosphorus the count goes wrong too, since they have a hydrogen on the phosphorus itself.

A rule with misses like these is still useful. It tells you in ten seconds whether an acid is weak, middling or strong. It does not tell you which of two acids is the stronger if both have the same count.

::: figure fig:hal-check-order-acids {fig=i1-11-check-order-acids width=0.9}
For the check: four oxoacids, drawn with their hydrogens.
:::

::: check chk:four-acids-of-chlorine
1. Count the bare oxygens of the four acids in @fig:hal-check-order-acids, and put them in order from the weakest to the strongest.
2. The rule foretells the same $\mathrm{p}K_\mathrm{a}$ for $\ce{HNO2}$ and $\ce{HClO2}$. How far is each from it?
3. Which ion will catch a proton more easily, $\ce{ClO-}$ or $\ce{ClO3-}$? Give the reason with the charge.
4. Selenic acid, $\ce{H2SeO4}$, and selenous acid, $\ce{H2SeO3}$: what do you expect for each? The second one has been measured at 2.57.
:::

The ion of the strongest one, perchlorate, was found in the soil of Mars, and Chapter 3 tells why it can lie there quietly [@hecht2009]. The weakest one is much nearer to you. If your tap water is treated with chlorine, it is in the glass.
