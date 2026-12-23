---
title: Which Base Takes It?
---

A base takes the alpha hydrogen, and an enolate is left. But is it one molecule in fifty, or all of them? You can say it before anybody opens a bottle. All you need is two acid numbers and one subtraction.

## Two acids and one proton {#sec:alp-two-acids}

Let HA be the ketone and let B be the base. The proton can sit on the one or on the other:

$$ \ce{HA + B- <=> A- + HB}. $$ {#eq:alp-swap}

On each side stands one acid. The proton stays for the most part with the *weaker* acid, the one with the larger number, because this one holds it better. You know this from @sec:whe-choose. Now make it a number.

::: derivation der:alp-share-of-enolate (From two numbers to a share) {lean="none: algebra with two acid constants"}
**Question.** A base and a C−H acid meet in equal amounts. Which part of the acid becomes enolate?

**Plan.** Find the constant from the two acid numbers. Then find the share that belongs to the constant.

**Step 1.** Divide the acid constant of HA by that of HB. The $\ce{H+}$ cancels:
$$ \frac{K_\mathrm{a}(\ce{HA})}{K_\mathrm{a}(\ce{HB})} = \frac{[\ce{A-}][\ce{HB}]}{[\ce{HA}][\ce{B-}]} = K. $$

**Step 2.** The acid numbers are negative logarithms, so the division is a subtraction:
$$ K = 10^{\,\mathrm{p}K_\mathrm{a}(\ce{HB}) - \mathrm{p}K_\mathrm{a}(\ce{HA})}. $$ {#eq:alp-constant}

**Step 3.** Let $x$ be the part of HA that has reacted. Each reaction makes one $\ce{A-}$ and one HB, and it uses up one HA and one $\ce{B-}$. So the first two are $x$ and the others are $1 - x$:
$$ K = \frac{x^2}{(1 - x)^2}, \qquad \text{and with the root} \qquad x = \frac{\sqrt{K}}{1 + \sqrt{K}}. $$ {#eq:alp-share}

**Check.** For $K = 1$ the two acids are equal, and $x = \tfrac12$. For a tiny $K$ the share is close to $\sqrt{K}$ and not to $K$. For a large $K$ it comes near to 1 and never passes it.
:::

The root is easy to forget. A constant of $10^{-4}$ does not mean one in ten thousand. It means one in a hundred.

::: example ex:alp-ethoxide
**Ethoxide and acetone.** *Ethanol has 15.9 and acetone has 19.3. How much enolate is there at equal amounts?*

*Solution.* $K = 10^{15.9 - 19.3} = 10^{-3.4} = 4.0 \times 10^{-4}$. The root is 0.020. So $x = 0.020/1.020 = 0.0196$, about 2 %.

*Check.* Put it in again: $0.0196^2/0.9804^2 = 4.0 \times 10^{-4}$. The proton is mostly with acetone, and this is right, because acetone is the weaker acid.
:::

::: example ex:alp-strong-base
**A base from an amine.** *Di(propan-2-yl)amine, a crowded amine, has the number 36 [@reich2024]. Its ion is a strong base. Such bases catch fire with water and with air, so they are for trained people. How much enolate does it make from acetone?*

*Solution.* $K = 10^{36 - 19.3} = 10^{16.7} = 5 \times 10^{16}$. The root is $2.2 \times 10^{8}$. So the part of acetone that is left is about one in 200 million.

*Check.* In one microgram of acetone there are $10^{16}$ molecules, and about 50 million of them would still be acetone. "All" is a good word for the desk, and it is not the same as "each one". The number 36 was measured in another liquid than the 19.3, so do not trust the exponent to the last digit.
:::

## A ladder of bases {#sec:alp-ladder-of-bases}

Put acids and bases on one ladder, as in @fig:alp-bases. Each base stands at the height of its acid. A base takes protons from all acids that stand *lower* than itself, and leaves most of the protons on those that stand higher.

::: figure fig:alp-bases {fig=o2-06-ladder-of-bases width=1}
Left, the C−H acids. Right, the bases, each at the number of its acid. Draw a line from a base to an acid. If the line goes down, most of the acid becomes enolate.
:::

@fig:alp-difference has the same as a curve. It rises from nothing to all within about four units on each side of zero. Outside this window, one more unit changes the word "nearly all" no more.

::: figure fig:alp-difference {fig=o2-06-share-by-difference width=1}
The share of enolate at equal amounts, against the difference of the two numbers. The three marks are ethoxide with acetone, with ethyl 3-oxobutanoate and with ethanal.
:::

::: figure fig:alp-chooser {fig=o2-06-enolate-base-chooser width=1 interactive=enolate-base-chooser}
Choose one of three bases and one of four C−H acids. You see the two numbers, their difference and the share. Ethoxide and the amide base are there in the same amount as the acid. For hydroxide the figure uses @eq:alp-in-water with \qty{0.1}{mol/L}. Before you look, say if the proton goes up or down.
:::

## Hydroxide in water {#sec:alp-hydroxide}

With hydroxide in water the sum is a little different, for water is the solvent, and there is far more of it than of anything else. So water does not appear in the constant, as in @sec:pro-constant, and the acid number of water is 14.0:

$$ \frac{[\text{enolate}]}{[\text{ketone}]} = 10^{\,14.0 - \mathrm{p}K_\mathrm{a}} \times [\ce{OH-}], \qquad [\ce{OH-}] \text{ in mol/L}. $$ {#eq:alp-in-water}

For ethanal in water with \qty{0.1}{mol/L} of hydroxide this is $10^{-2.7} \times 0.1 = 2 \times 10^{-4}$. One molecule out of 5000 is an enolate. For acetone it is $5 \times 10^{-7}$, one in two million.

You could also turn the formula round, as in @sec:buf-turn-round: the share is one half when the pH is equal to the acid number. For pentane-2,4-dione this is at pH 9. For acetone it would be at pH 19, and no water reaches it.

## Little or all: which is better? {#sec:alp-little-or-all}

It seems that the strong base always wins. But "all" is not always what you want. Think of the aldol of Chapter 7: an enolate attacks a molecule of the *same* ketone. If all of the ketone has become enolate, nobody is left to be attacked. With 2 % there are 49 partners for each enolate.

When the partner is another substance, it is the other way round. Then you want no ketone left, for it would take part in the game. So the question is not "which base is strong enough?". It is "how much enolate do I want at one moment?" The table below has the three cases.

| Enolate at one moment | When | Base |
| ------------------------ | ------------------------------ | -------------------- |
| a trace | it is caught and made again | hydroxide or an alkoxide |
| nearly all, C−H between two C=O | another partner waits | an alkoxide is enough |
| nearly all, simple ketone or ester | another partner waits | a base near 36 |

Table: How much enolate for which purpose. {#tbl:alp-plan}

There is one more trap. A base can also be a nucleophile. A hydroxide ion that meets an ester can add to C=O, move A, and then the ester falls apart. The two moves run side by side. So one chooses for an ester an alkoxide with the same OR as the ester has. When it adds and a group leaves, the same ester is there again. Or one takes a base that is so crowded that it reaches an H atom at the edge of the molecule, and not a carbon atom in the middle. The amine with 36 has two branched groups for this reason.

::: check chk:alp-enough
1. For each of the four pairs in @fig:alp-check-enough decide without a calculator: a trace, or nearly all?
2. For ethanal with ethoxide at equal amounts, compute $K$ and the share.
3. A friend has $K = 10^{-6}$ and says: "One molecule in a million is enolate." What did he forget?
4. Ethyl acetate has 25.6. Which of the two bases, ethoxide or the amide base with 36, makes nearly all of it into enolate?
5. At which pH in water is one half of ethyl 3-oxobutanoate an enolate?
:::

::: figure fig:alp-check-enough {fig=o2-06-check-is-it-enough width=1}
Four pairs for @chk:alp-enough, each with its two numbers.
:::
