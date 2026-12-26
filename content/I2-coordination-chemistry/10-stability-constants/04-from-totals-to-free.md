---
title: From What You Put In to What Is Free
---

All shares hang on the *free* ammonia. But nobody puts "free ammonia" into a glass. One puts in ammonia, and a part of it is taken by the metal. How much is left?

## A circle, and how to get out {#sec:stb-circle}

Take 0.010 mol/L of nickel and 0.10 mol/L of ammonia. A quick guess goes like this. Six places for each nickel ion, that is 0.060 mol/L, so 0.040 mol/L stays free.

Test it. At 0.040 mol/L free the mean number is 3.13, and not 6. So the nickel holds 0.031 mol/L, and together with the free part this makes 0.071. But 0.10 was put in. The guess does not fit itself.

::: figure fig:stb-where {fig=i2-10-where-is-the-ammonia width=1}
Where the ammonia is. All that was put in is either free or held. To know what is held one needs the mean number, and to know the mean number one needs what is free.
:::

It looks like a circle. To find the free ligand you need $\bar n$, and to find $\bar n$ you need the free ligand. But a circle of two conditions is an equation:

$$[\ce{L}] + c_\mathrm{M}\,\bar n([\ce{L}]) = c_\mathrm{L}$$

One unknown, and both terms on the left can be computed for any value you like to try. For six steps no simple formula gives the answer. You do not need one. You need to know that there *is* an answer, and only one.

::: law law:stb-one-solution (One answer)
Let all $\beta_n$ be positive. Then the left side of $[\ce{L}] + c_\mathrm{M}\,\bar n([\ce{L}]) = c_\mathrm{L}$ grows whenever $[\ce{L}]$ grows. For each $c_\mathrm{L} > 0$ there is exactly one free concentration that fits.
:::

Why does it always grow? The first term is $[\ce{L}]$ itself. The second can only grow too, because with more free ligand each step moves forwards, and the mean number rises. (@exr:stb-one-answer has the proof. It is short, and there is a surprise in it.) At $[\ce{L}] = 0$ the left side is 0, and it gets as large as you want. A curve that climbs from 0 and never turns crosses each height once.

::: figure fig:stb-one-crossing {fig=i2-10-one-crossing width=1}
Free ammonia and held ammonia, one on top of the other, for 0.010 mol/L of nickel. The upper edge is their sum. It crosses the line of 0.10 mol/L once, at 0.0646 mol/L of free ammonia.
:::

So a chemist never has to ask which of several solutions is the real one. In mathematics an equation of the seventh degree may have seven. Only one of them is a glass.

## Halve the gap {#sec:stb-halving}

Now a method that needs no idea, only patience. The answer lies between 0 and 0.10. Try the middle. If the sum is too high, the answer is below, and if it is too low, above. Half of the gap is gone. Do it again.

::: figure fig:stb-halve {fig=i2-10-halve-the-gap width=1}
Eight tries for 0.010 mol/L of nickel and 0.10 mol/L of ammonia. Each try halves the piece in which the answer must lie. After the eighth the piece is 0.0004 mol/L wide.
:::

Each step wins the same: a factor of two. Ten steps make a factor of 1000, and so three more digits. It is slow, and it cannot fail. The law above is the reason why it cannot.

::: example ex:stb-from-totals (Nickel 0.010 and ammonia 0.10 mol/L)
*The question.* What is free, and which ions are in the solution?

*Halving* gives $[\ce{NH3}] = 0.0646$ mol/L.

*The shares* at this concentration, by @der:stb-share-of-each, for 0 to 6 ammonia: 0.0, 0.9, 10.7, 37.0, 37.0, 13.4 and 0.9 percent.

*The mean.* $\bar n = 0.009 + 2 \times 0.107 + 3 \times 0.370 + 4 \times 0.370 + 5 \times 0.134 + 6 \times 0.009 = 3.54$.

*Test.* Held: $0.010 \times 3.54 = 0.0354$. Free and held: $0.0646 + 0.0354 = 0.1000$. That is what was put in.

*What does it say?* There were ten ammonia molecules for each nickel ion, and still only one ion in a hundred has six. The ions with three and with four are equally common, and together they are three quarters.
:::

Do not leave out the test. It takes one line, and it finds a slip in the shares, in the mean and in the halving.

::: figure fig:stb-free-total {fig=i2-10-free-against-total width=1 interactive=free-against-total}
What stays free of the ammonia that was put in, for three amounts of nickel. The thin line would hold if nickel took nothing. On the screen you slide the nickel and the ammonia, and the shares follow. These are numbers to read, and no solution to make.
:::

With little nickel almost all the ammonia is free, and the quick guess "free is what I put in" is good. With 0.0010 mol/L of nickel it is 0.096 of 0.10. With much nickel the guess is bad. So the question is always: *is there much more ligand than metal?* If yes, you are done without halving.

One more thing follows from the equation, and it surprises many. Add water. Nothing is taken away, and both amounts stay the same. But at a tenth of both concentrations $\bar n$ falls from 3.54 to 1.82. (We compute with the same constants, as if the ammonium salt were as strong as before.) A complex can fall apart because it is thin.

::: check chk:stb-more-or-less
Look at the four lines of @fig:stb-check-totals. For each one say whether the claim is right, without halving.
:::

::: figure fig:stb-check-totals {fig=i2-10-check-more-or-less width=1}
For @chk:stb-more-or-less. Four solutions of nickel with ammonia, and a claim about each.
:::

## Where the constants come from {#sec:stb-how-measured}

We went from constants to what is free. The person who measures goes the other way. He knows what he put in, he measures what is free, and he computes $\bar n$ by @def:stb-mean-number. Do that for many solutions, and you have a curve. The constants are the numbers that make the computed curve lie on the measured one.

So all depends on one skill: to measure the free ligand without disturbing the mixture.

In 1931 Bjerrum used the gas. Above a solution of ammonia there is ammonia in the air, and its pressure is proportional to the *free* ammonia in the water. (This is Henry's law, @law:mix-henry.) The ammonia that a copper ion holds has no pressure. He let air stream through the solution and then through acid, which caught the ammonia, and he measured how much it had caught. For one of the weak solutions this could take 250 litres of air [@bjerrum1931].

In 1941 he published a quicker way, and it became the usual one [@wikipediastability2026]. Most ligands take a proton as well as a metal ion. So acid is a second partner for the ligand, and a glass electrode reads how much acid is left. If you know how firmly the ligand holds its protons, you can compute from the pH what is free.

::: figure fig:stb-glass-electrode {fig=i2-10-glass-electrode-finds-beta width=1}
Zinc(II) with en. Points: the first fifteen lines of a table of 1945, each one from a pH. Line: computed from three constants, $\log K$ 5.92, 5.15 and 1.86. The curve waits at two, because the third en is held so much less firmly [@bjerrum1945].
:::

Look at the plateau. The curve climbs to two, rests, and climbs again. You can see without any sum that the third constant is far from the second. And count: there are fifteen points and only three constants, so the line could have missed most of them. That it does not is the evidence for the steps.
