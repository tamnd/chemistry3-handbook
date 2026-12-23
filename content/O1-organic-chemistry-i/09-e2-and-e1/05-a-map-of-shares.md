---
title: A Map of Shares
---

"Which reaction wins?" Learners ask this before each examination, and they hope for a list to learn by heart. Now look at a real flask. 2-Bromopropane and ethoxide in ethanol at 55 °C give 79 % alkene and 21 % ether [@dhar1948]. Who has won? The question has no good answer. A better one is this: *how much goes each way, and what can I change?*

## Four ways, two kinds of product {#sec:eli-four-ways}

You know four ways out of a bromide now. @fig:eli-four-ways puts them around 2-bromopropane. Two of them need the partner in the slow step, SN2 and E2. Two of them do not, SN1 and E1.

::: figure fig:eli-four-ways {fig=o1-09-four-ways-out width=1}
One bromide and four ways out. On the left stands the ether, and on the right the alkene. The two upper ways need ethoxide in the slow step. The two lower ways share a slow step without a partner, and they part at the cation.
:::

All four ways start in one valley, so their streams add up, as in @law:sub-rate-sum. The first bracket belongs to the partner, and the second one does not:

<!-- chb:allow U003 c is an amount in each litre, and the check reads the speed of light -->
$$ r = (k_\mathrm{SN2} + k_\mathrm{E2})\,c_\mathrm{RX}\,c_\mathrm{B} + (k_\mathrm{SN1} + k_\mathrm{E1})\,c_\mathrm{RX}. $$ {#eq:eli-four-streams}

Think of a flask with much of a strong base. Then the first bracket is far larger than the second. The part that becomes alkene is the E2 stream divided by the sum of both streams, and the two concentrations drop out:

$$ x_\mathrm{alkene} = \frac{k_\mathrm{E2}}{k_\mathrm{SN2} + k_\mathrm{E2}}. $$ {#eq:eli-share}

::: example ex:eli-four-shares
**Three brothers, three shares.** *With ethoxide in ethanol at 55 °C these constants were measured, in* $10^{-5}$ *L/(mol s)* [@dhar1948]. *Bromoethane: 118 for SN2 and 1.2 for E2. 2-Bromopropane: 2.1 and 7.6. 2-Bromo-2-methylpropane: too small to measure, and 50. Which part of each becomes an alkene?*

*Solution.* By @eq:eli-share it is $1.2/119.2 = 1.0$ % for bromoethane and $7.6/9.7 = 78$ % for 2-bromopropane. For the last one nearly all of it becomes an alkene, near 100 %.

*Check.* The paper prints 79 % for 2-bromopropane, and the last digit differs because the constants are rounded. This is a check of our sum, and not a second measurement. The authors timed the whole reaction and found the share of alkene, and then they split the rate with this share.
:::

Look at the constants in @fig:eli-brothers one after the other. From the first to the third bromide the E2 constant grows, from 1.2 to 7.6 to 50. That is a factor of 40. The SN2 constant falls by much more. So the third bromide does not give an alkene because E2 is so fast. It gives an alkene because the other door has closed.

::: figure fig:eli-brothers {fig=o1-09-four-brothers-table width=1}
The four brothers with ethoxide in ethanol at 55 °C. Left, the constants of the two ways, on a scale where each line is a factor of ten. Right, the shares that follow. Bromomethane has no neighbour carbon atom, so it has no way to an alkene. The rounded constants give 78 % for 2-bromopropane, and the paper itself prints 79 %.
:::

::: misconception mis:eli-one-winner
"A secondary bromide with a strong base gives E2, so I write the alkene and I am done." Many lists for examinations sound like this. @fig:eli-wins shows what the list hides: one molecule in five becomes an ether. A share of 79 to 21 belongs to two hills that differ by 3.6 kJ/mol at 55 °C. Such a small difference gives you a main product, and never a pure one (@sec:eli-four-ways).
:::

::: figure fig:eli-wins {fig=o1-09-error-wins width=1}
Left, what the answer "E2 wins" lets you expect. Right, what 100 molecules of 2-bromopropane do with ethoxide at 55 °C.
:::

## Three questions in this order {#sec:eli-ask}

How do you foretell the shares for a new flask? Ask three questions, and ask them in the order of @fig:eli-ask. Each one closes some of the ways.

::: figure fig:eli-ask {fig=o1-09-ask-in-this-order width=1}
Three questions. The carbon atom comes first, the partner second, and the temperature last. After each question fewer ways are left. A carbon atom with two groups keeps all four.
:::

**Which carbon atom?** Count its neighbours. A free carbon atom lets SN2 in, and it gives no cation. Three carbon groups close the door to SN2 and make the cation cheap. Then look one atom further. Without a hydrogen atom on a neighbour there is no elimination at all. With a branch there, the way from behind is crowded and the new double bond has more groups. So 1-bromo-2-methylpropane gives 60 % alkene with a little ethoxide at 55 °C, and bromoethane gives 1 % [@dhar1948]. Both have the bromine atom at the end of a chain.

**Which partner?** Here two scales come in, and learners often mix them up. A good base pulls protons. A good nucleophile is fast at carbon. Look at one pair in methanol. Methanethiolate, $\ce{CH3S-}$, is about 100 times the better nucleophile. Methoxide, $\ce{CH3O-}$, is in methanol about a million times the stronger base. Give each of them to 2-bromopropane, and the first one makes mostly the exchange product, the second one mostly the alkene [@reusch2023e2].

**How warm?** Warmth moves the share toward the alkene, but only by some parts in a hundred (@sec:eli-warm). So this question comes last.

::: misconception mis:eli-base-is-nucleophile
"A strong base is a good nucleophile, and a good nucleophile is a strong base." For small oxygen ions both are true, and so the two words seem to mean one thing. Sulfur and iodine show that they do not. The iodide ion is a good nucleophile and a base of almost no strength. The *tert*-butoxide ion is a strong base and too large for most carbon atoms. In interviews learners showed gaps at this place: what a base is, what a nucleophile is, and how strong each one is [@cruzramirez2014]. Ask two questions about each partner, and never one (@sec:eli-ask).
:::

::: example ex:eli-phenyl-helps
**A ring next door.** *With 0.1 mol/L ethoxide at 55 °C the E2 constant of bromoethane is* $1.6 \times 10^{-5}$ *L/(mol s). For (2-bromoethyl)benzene, with a phenyl group on the neighbour carbon atom, it is* $561 \times 10^{-5}$ [@dhar1948]. *How much does the phenyl group help, how many kJ/mol is this, and why does it help?*

*Solution.* The factor is $561/1.6 = 350$. At 55 °C, $RT$ is 2.73 kJ/mol, so the hill is lower by $2.73 \times \ln 350 = 16$ kJ/mol.

The new double bond stands beside the ring. Its cloud and the clouds of the ring lie side by side and share their electrons. On the pass the double bond is half made, and so a part of this help is there already. The ring helps in a second way too. It can hold some of the minus charge that comes over from the $\ce{C-H}$ bond.

*Check.* Bromoethane has three hydrogen atoms that can leave, and the bromide with the ring has only two. So the count speaks against the ring, and it still wins by a factor of 350.
:::

## The map {#sec:eli-map}

@fig:eli-map collects what this chapter and Chapter 8 have measured. Each row is a bromide and each column is a kind of partner. The number is the share of alkene.

::: figure fig:eli-map {fig=o1-09-share-map width=1 interactive=map-walker}
The share of alkene in percent. A full field was measured. A light field follows from the structure: without a hydrogen atom on a neighbour there is no alkene. In a dashed field we found no number that we could check. The fields of one row differ in more than the partner. For 2-bromopropane the 5 % belongs to ethanol with 40 % water at 80 °C, and the 79 % to ethanol with much ethoxide at 55 °C. The 60 % was measured with only 0.1 mol/L of ethoxide.
:::

Read the map in two directions. Down the last column the share climbs from 0 to nearly 100. That is the carbon atom at work. Along the row of 2-bromopropane it climbs from 5 to 79. That is mostly the partner at work, though the solvent and the temperature changed as well. The two directions together give you most of what you need to choose conditions.

The dashed fields are part of the map as well. You can still foretell something for them. Bromide, iodide and the ions of sulfur are weak bases, so the first column should be low for the upper rows. But this is a guess with a reason, and not a number. Say so when you use it. In an examination and in a laboratory these are three different sentences: "79 %, measured", "mostly exchange, I expect", and "I do not know".

## How to get the ether {#sec:eli-ether}

Now you can help the student of the first page. Her plan had the right arrows. What did it forget?

::: example ex:eli-why-the-ether-failed
**Why the ether failed.** *The plan was an ether from 2-bromo-2-methylpropane and ethoxide. Use the map to say what went wrong, and give a better plan.*

*Solution.* First question: the carbon atom with the bromine holds three methyl groups. The way from behind is closed, and nine hydrogen atoms stand around it. Second question: ethoxide is a strong base. So the flask stands in the last field of the map, with 91 % alkene at 25 °C and nearly all of it at 55 °C. The little ether that forms comes by SN1.

An ether has two halves, and each half can bring the bromine. The other plan is the *tert*-butoxide ion and bromoethane, as in @fig:eli-two-ways. Now the crowded carbon atom holds the oxygen atom, and nobody has to come to it from behind. The carbon atom with the bromine is free.

*Check.* Is the second plan sure? With ethoxide, bromoethane gives 1 % alkene. The base of the second plan is larger, and a large base is slower at carbon, so the share will be higher than 1 %. The map has no number for this case. For the ether with a methyl group there is no such doubt: bromomethane has no neighbour, and no alkene can form.
:::

::: figure fig:eli-two-ways {fig=o1-09-two-ways-to-an-ether width=1}
Two plans for one ether. Above, the crowded half brings the bromine, and nearly all of it becomes an alkene. Below, the crowded half brings the oxygen, and the free carbon atom takes it.
:::

This is a plan on paper and no recipe. The bromides are harmful, ethoxide burns skin and eyes, and only trained people work with them.

This way of making ethers has a name, and you will meet it again as @def:oxy-williamson in Chapter 13. The rule behind it is now your own: let the free carbon atom bring the leaving group.

What about the gas in the balloon? For the student it was a loss. For someone who needs 2-methylpropene the same result is a success. A flask does not know which product you call the right one. It only follows the hills.

::: check chk:eli-use-the-map
1. @fig:eli-check-map has three flasks as points on the map. Give the main product of each one, and say how sure you are.
2. A bromide and ethoxide have $k_\mathrm{SN2} = 6$ and $k_\mathrm{E2} = 4$ in the same unit. Which part becomes an alkene?
3. You double the amount of ethoxide in a flask where only SN2 and E2 run. What happens to the rate, and what happens to the shares?
4. Which two halves would you choose for the ether $\ce{CH3-O-CH(CH3)2}$, and why?
:::

::: figure fig:eli-check-map {fig=o1-09-check-use-the-map width=1}
Three points on the map for the check questions.
:::
