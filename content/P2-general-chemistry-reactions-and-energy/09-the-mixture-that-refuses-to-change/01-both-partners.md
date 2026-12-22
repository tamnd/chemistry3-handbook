---
title: Both partners
---

The acid in the two beakers was the same. In pure water the pH fell from 7.00 to 2.00. In the mixture it fell from 4.76 to 4.67. Five whole steps on one side, and nine hundredths of a step on the other. Where did the protons go?

## Count the protons {#sec:buf-count}

In 1.0 mL of hydrochloric acid with \qty{1.0}{mol/L} there is \qty{1.0}{mmol} of $\ce{H3O+}$. In water it has nobody to go to. All of it stays as $\ce{H3O+}$ in 101 mL, so the concentration is \qty{0.0099}{mol/L}, and the pH is 2.00.

In the other beaker sit \qty{10}{mmol} of ethanoic acid and \qty{10}{mmol} of ethanoate ions. Ethanoate is a base. An oxonium ion that comes by gives its proton to it:

$$ \ce{H3O+ + CH3COO- <=> CH3COOH + H2O} $$ {#eq:buf-take}

How far does this go? It is the acid reaction of Chapter 8, read from right to left, so its constant is $1/K_\mathrm{a} = 1/(1.74\times10^{-5}) = 58{,}000$. That is far to the right. As long as ethanoate is there, hardly a free proton survives. The millimole of $\ce{H3O+}$ becomes a millimole of ethanoic acid. @fig:buf-before-after shows the books of both beakers.

::: figure fig:buf-before-after {fig=p2-09-before-after width=1}
Before and after 1.0 mmol of strong acid. In water the acid stays what it was. In the mixture one bar loses what the other gains, and $\ce{H3O+}$ is far too little to see: 0.0021 mmol at the end.
:::

So the acid did not vanish. It changed its form. A strong acid came in, and a weak acid is what you find. The strong one holds its protons out to everybody, and the weak one keeps them. The pH counts only what is held out.

## And a base? {#sec:buf-and-a-base}

Now let somebody add a strong base instead, \qty{1.0}{mmol} of $\ce{OH-}$. In water the pH jumps from 7.00 to 12.00. In the mixture the other partner answers:

$$ \ce{OH- + CH3COOH <=> CH3COO- + H2O} $$ {#eq:buf-give}

What is the constant of this one? Use fact 4 of the last chapter, $K_\mathrm{w} = [\ce{H3O+}][\ce{OH-}]$. Then $[\ce{CH3COO-}]/([\ce{CH3COOH}][\ce{OH-}])$ is $K_\mathrm{a}/K_\mathrm{w}$, and this is $1.7\times10^{9}$. It goes even further. The hydroxide takes a proton from a molecule of the acid, and the pH climbs only to 4.85.

@fig:buf-partners-in-a-box plays both with 20 particles. In each case one particle changes sides. The total stays 20.

::: figure fig:buf-partners-in-a-box {fig=p2-09-partners-in-a-box width=1}
Ten molecules of a weak acid and ten ions of its base, in the middle. At the left an oxonium ion has come in, at the right a hydroxide ion. Water and the other ions are left out.
:::

## Would one partner do? {#sec:buf-one-partner}

You may think that the acid is there for the show, and that a base like ethanoate could do all the work against an acid. Test it on paper. Take 100 mL of four liquids, and add \qty{1.0}{mmol} of strong acid or of strong base to each.

| In 100 mL | at the start | with acid | with base |
| ------------------------ | --- | --- | --- |
| water | 7.00 | 2.00 | 12.00 |
| 10 mmol ethanoic acid | 2.88 | 2.00 | 3.81 |
| 10 mmol ethanoate | 8.88 | 5.71 | 12.00 |
| 10 mmol of each | 4.76 | 4.67 | 4.85 |

@fig:buf-four-liquids draws these numbers.

::: figure fig:buf-four-liquids {fig=p2-09-four-liquids width=1}
A dot is the start. The arrows show where \qty{1.0}{mmol} of strong acid or of strong base sends the pH of 100 mL. The last row has room for two short bars only.
:::

The second row has a partner for the base only. Acid goes straight through, and the pH ends where it ends in water. The third row is its mirror. It takes all the acid in, as you hoped, and still the pH drops by more than three steps. Why does it, if no free proton is left? Because at the start there was almost no ethanoic acid in the glass, and now there is a millimole. That is 1,300 times as much as before. In the last row the same millimole joins ten that were there before, and nobody notices.

That is the whole trick, and it has two halves. Each partner takes one kind of visitor. And because there is much of *both*, one more or one less is a small change.

::: definition def:buf-buffer (Buffer solution) {lean="none: a definition, with nothing to prove"}
A **buffer solution**, or *buffer*, holds a weak acid and its conjugate base, both in much larger amounts than the acid or the base that is added to it.
:::

@fig:buf-three-views-buffer has the idea in the three languages of this book.

::: figure fig:buf-three-views-buffer {fig=p2-09-three-views-buffer width=1}
A buffer in three views. The marked proton comes with the oxonium ion, and it stays on the ethanoate ion.
:::

Look at the definition again and see what it does not say. It does not say that the pH is 7. This buffer sits at 4.76, and one of ammonia and the ammonium ion sits at 9.25. It does not say that the pH stays the same. It went down by 0.09, and it had to, because the mixture is a different one now. And it says *weak*. Hydrochloric acid and chloride do not make a buffer. Chloride is the conjugate base of $\ce{HCl}$, that is true, but it takes no proton from $\ce{H3O+}$.

## Three ways to the same glass {#sec:buf-three-ways}

A bottle labelled "buffer" has nothing special in it. How does a laboratory get one? The direct way is to dissolve both partners. But there are two more ways, and in both of them a reaction makes the missing partner for you. @fig:buf-make-a-buffer has all three.

::: figure fig:buf-make-a-buffer {fig=p2-09-make-a-buffer width=1}
Three recipes for 200 mL of the same buffer, with 10 mmol of each partner. The strong acid or base is always the smaller amount, and it is used up. The sodium and chloride ions do nothing.
:::

Look at the middle way. There are \qty{20}{mmol} of the weak acid and only \qty{10}{mmol} of sodium hydroxide. The hydroxide turns half of the acid into its base, and half stays. In the third way hydrochloric acid turns half of the base into the acid. The word *half* matters. With \qty{20}{mmol} of sodium hydroxide all of the acid would be gone, and the glass would hold one partner only.

This also tells you what is not a buffer, even if the label reads "weak acid and strong base". Always do the reaction first, in millimoles. Then look at what is left. @fig:buf-left-over does it for the two glasses of the example.

::: example ex:buf-is-it-one (Is it a buffer?)
A student mixes 50 mL of ammonia with \qty{0.10}{mol/L} and 30 mL of hydrochloric acid with \qty{0.10}{mol/L}. A second one takes 50 mL of each.

*First glass.* There are \qty{5.0}{mmol} of $\ce{NH3}$ and \qty{3.0}{mmol} of $\ce{H3O+}$. The reaction $\ce{NH3 + H3O+ -> NH4+ + H2O}$ goes nearly to the end, with $K = 10^{9.25}$. What is left is \qty{2.0}{mmol} of $\ce{NH3}$ and \qty{3.0}{mmol} of $\ce{NH4+}$. Both partners are there. It is a buffer.

*Second glass.* Now \qty{5.0}{mmol} meet \qty{5.0}{mmol}. All the ammonia becomes $\ce{NH4+}$, and nobody is left to take the next proton. It is a solution of ammonium chloride and no buffer.
:::

::: figure fig:buf-left-over {fig=p2-09-left-over width=1}
The two glasses in millimoles, before and after the reaction. In the first there is some ammonia left beside the ammonium ion. In the second there is none.
:::

Our second cup was made in the middle way. It had one gram of citric acid in it and a little more of baking soda, which is a base. It foamed, and when the foam was gone, the last proton of the citric acid was only partly taken. So both partners were there, without colour and without smell.

::: check chk:both-partners
1. A buffer holds $\ce{HCO3-}$ and $\ce{CO3^2-}$. Which one meets an added acid, and what does it become? Which one meets an added base?
2. A glass holds \qty{4.0}{mmol} of methanoic acid, $\ce{HCOOH}$, and \qty{6.0}{mmol} of $\ce{HCOO-}$. Somebody adds \qty{1.0}{mmol} of $\ce{OH-}$. What is in the glass now?
3. Which of these is a buffer? (a) \qty{10}{mmol} $\ce{NaCl}$ and \qty{10}{mmol} $\ce{HCl}$. (b) \qty{10}{mmol} $\ce{CH3COOH}$ and \qty{4}{mmol} $\ce{NaOH}$. (c) \qty{10}{mmol} $\ce{CH3COOH}$ and \qty{10}{mmol} $\ce{NaOH}$.
4. The second liquid of the table, ethanoic acid by itself, already holds some ethanoate, because a little of it is split. Why is that not enough?
:::

We have put 4.67 and 4.85 into a table, and you had to take our word for them. A pencil is enough to get them, and the volume of the glass does not even matter. How can that be?
