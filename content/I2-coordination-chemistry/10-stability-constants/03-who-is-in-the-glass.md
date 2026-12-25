---
title: Who Is in the Glass
---

Six constants are a list. A glass is a mixture. How do we get from the one to the other? With one piece of algebra, and it is always the same one.

## The share of each ion {#sec:stb-shares}

::: derivation der:stb-share-of-each (The share of each ion) {lean="none: a sum of terms, and each term over the sum"}
We know $\beta_1, \beta_2, \dots$ and the free ligand $[\ce{L}]$.

*Each ion through one.* From the definition of $\beta_n$: $[\ce{ML_n}] = \beta_n\,[\ce{L}]^n\,[\ce{M}]$. So the amount of each ion is known as soon as one knows the bare one.

*All together.* The metal is somewhere: $c_\mathrm{M} = [\ce{M}]\,(1 + \beta_1[\ce{L}] + \beta_2[\ce{L}]^2 + \dots)$.

*The share.* Divide, and $[\ce{M}]$ falls out:

$$\alpha_n = \frac{[\ce{ML_n}]}{c_\mathrm{M}} = \frac{\beta_n[\ce{L}]^n}{\sum_j \beta_j[\ce{L}]^j} \qquad \text{with } \beta_0 = 1$$

*What does it say?* The shares depend on the free ligand and on nothing else. Whether there is much metal in the glass or little does not matter.
:::

::: example ex:stb-shares-at-one-hundredth (Nickel with 0.010 mol/L of free ammonia)
*The question.* Which ions are there, and how many of each?

*The terms.* $\beta_n[\ce{L}]^n$ with $[\ce{L}] = 0.010$, so each logarithm is $\log\beta_n - 2n$:

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\log\beta_n$ | 0 | 2.795 | 5.035 | 6.765 | 7.955 | 8.705 | 8.735 |
| $\beta_n[\ce{L}]^n$ | 1 | 6.24 | 10.84 | 5.82 | 0.90 | 0.05 | 0.0005 |
| share | 4.0 % | 25.1 % | 43.6 % | 23.4 % | 3.6 % | 0.2 % | 0.0 % |

*The sum* of the terms is 24.85. Each share is its term over this sum.

*Test.* The shares add up to 99.9 percent, and the rest is rounding. Two neighbours: $43.6/25.1 = 1.74$, and $K_2[\ce{L}] = 173.8 \times 0.010 = 1.74$.

*What does it say?* Seven kinds of ion are in the glass. The most common one has less than half.
:::

Do this for many concentrations and draw it.

::: figure fig:stb-shares {fig=i2-10-shares-against-free-ammonia width=1 interactive=shares-against-free-ammonia}
The shares of the ions with 0 to 6 ammonia, against the free ammonia. The lower axis goes in powers of ten. On the screen you can take one of four metals and slide the ammonia. These are data to read, and no solution to make. Nickel(II), cobalt(II) and zinc(II) in 2 mol/L of an ammonium salt at 30 °C, copper(II) at 18 °C [@bjerrum1931; @bjerrum1945].
:::

::: figure fig:stb-cut {fig=i2-10-cut-through-the-curves width=1}
Five cuts through the curves of nickel. From left to right the free ammonia grows about threefold each time. In each cut three or four kinds of ion are common.
:::

Read the picture from left to right. The ion with water goes away. One hill after the other comes up and goes down again. The hills overlap everywhere. And at the right end the sixth ammonia comes slowly. At 1 mol/L of free ammonia only 47 percent of the nickel ions have all six, and 44 percent have five.

## The mean number {#sec:stb-mean}

::: definition def:stb-mean-number (Mean ligand number) {lean="none: a definition, with nothing to prove"}
The **mean ligand number** $\bar n$ is how many ligands a metal ion holds in the mean:

$$\bar n = \sum_n n\,\alpha_n = \frac{\text{ligand that is held}}{\text{all metal}} = \frac{c_\mathrm{L} - [\ce{L}]}{c_\mathrm{M}}$$

$c_\mathrm{L}$ and $c_\mathrm{M}$ are all the ligand and all the metal in the solution.
:::

The first form is for somebody who has the constants. The last form is for somebody who has a solution and no constants. It needs only what was put in and what is free. This was Bjerrum's way in. He measured the free ammonia, computed $\bar n$, and went from there to the constants. You will do the same with his numbers in @sec:stb-glasses-question.

::: figure fig:stb-mean-climbs {fig=i2-10-mean-number-climbs width=1}
The mean number of ammonia on nickel(II), cobalt(II), copper(II) and zinc(II), against the free ammonia. The curves climb without steps. Copper stops for a while at four.
:::

::: example ex:stb-mean-two-ways (The mean number at 0.010 mol/L)
*From the shares.* $0.251 + 2 \times 0.436 + 3 \times 0.234 + 4 \times 0.036 + 5 \times 0.002 = 1.98$.

*Turned round.* Suppose that all the nickel is 0.010 mol/L and that 0.0298 mol/L of ammonia was put in. Then 0.0198 is held, and $\bar n = 0.0198/0.010 = 1.98$.

*What does it say?* "Two" is the mean, and 43.6 percent have two. The other 56 percent do not.
:::

## Ten nickel ions {#sec:stb-ten-ions}

Take out the seven numbers from the start of the chapter. Ten nickel ions hold thirty ammonia molecules, so $\bar n = 3$. This happens at 0.034 mol/L of free ammonia. Of 100 ions these are the numbers from 0 to 6:

$$0.2 \quad 4.0 \quad 24.0 \quad 43.9 \quad 23.2 \quad 4.5 \quad 0.2$$

So of ten nickel ions about four have exactly three.

::: figure fig:stb-ten-nickel {fig=i2-10-ten-nickel-in-a-box width=1 interactive=ten-nickel-in-a-box}
Ten nickel ions that hold ten, twenty, thirty, forty or fifty ammonia molecules together, each molecule drawn as a dot at one of six places. The numbers of the ions are the whole numbers nearest to the shares that hold the right number of molecules together. A model made from numbers, to look at and to count. The water is left out.
:::

Compare this with the game of chips. There 31 of 100 had exactly three, by mere chance. Here it is 44. The rest of the fall that was not counting makes the difference: when each further ammonia is held a bit less firmly than by chance, a nickel ion with two gets the next one sooner than an ion with three. The numbers gather closer round the mean. But they do not gather on it.

::: figure fig:stb-no-pure {fig=i2-10-no-pure-three width=1}
The highest share that each ion of nickel ever gets, at the best concentration of free ammonia for it. No ion in the middle gets past 52 percent. The two ends can come as near to 100 percent as you like, if you take ammonia away or if there were no limit to it.
:::

So there is no solution in which all nickel carries three ammonia. It is not a question of care or of clean glass. The mixture *is* the equilibrium. If somebody could take out all other ions and leave those with three, these ions would share out their ammonia among themselves until the mixture is back.

::: figure fig:stb-error-three {fig=i2-10-error-all-take-three width=1}
Two drawings of ten nickel ions with thirty ammonia. The left one is the drawing that most of us make first. The right one has the shares.
:::

What if the steps are further apart? For en the constants of nickel are 7.66, 6.40 and 4.55. Now the ion with two reaches 81 percent, and the hills stand almost beside each other.

::: figure fig:stb-strong-steps {fig=i2-10-strong-steps-look-different width=1}
Nickel(II) with en, in 1 mol/L of a potassium salt at 30 °C [@bjerrum1945]. The further apart the constants are, the purer an ion in the middle can be. Look at the lower axis: this happens at far smaller concentrations than with ammonia.
:::

::: check chk:stb-read-curves
@fig:stb-check-curves has the curves of a metal with ammonia, without its name.

1. At which free ammonia are there as many ions with two as with one?
2. Which ions are there at the dashed line? Guess their shares and add them up.
3. What is $\bar n$ at the dashed line, from your shares?
4. Is the metal nickel, cobalt or zinc?
:::

::: figure fig:stb-check-curves {fig=i2-10-check-read-the-curves width=1}
For @chk:stb-read-curves. The numbers at the curves say how many ammonia the ion holds.
:::

## Light as a witness {#sec:stb-colour-test}

All this is computed from constants, and the constants come from the amount of free ammonia. Nobody has seen an ion with three ammonia. Is there a test that does not use ammonia at all?

There is one, and you can see it: the colour. A copper ion with water takes light far in the red. Each ammonia moves the band a little further into the visible. So each of the ions $\ce{Cu^2+}$, $\ce{[Cu(NH3)]^2+}$, $\ce{[Cu(NH3)2]^2+}$ and so on has a spectrum of its own, and a mixture takes light like the sum of its parts, each with its share.

Bjerrum let light through twelve solutions, at eight or nine wavelengths. The shares in each of them he knew already, from the constants. Now he needed six spectra, one for each ion, and one set of six had to fit all twelve mixtures. It did [@bjerrum1932].

::: figure fig:stb-colour-follows {fig=i2-10-colour-follows-shares width=1}
The light that copper(II) takes in seven of the twelve solutions. Points: measured in 1932. Lines: the mixture of the spectra of the single ions, with the shares computed from the constants of 1931. The numbers at the lines are the mean numbers of ammonia.
:::

Try to do it with two spectra only, the first and the last. At 650 nm the solution with $\bar n = 2.45$ takes three quarters as much light as the one with $\bar n = 4$, and at 546 nm only a little more than a quarter. A mixture of the two ends would have to take nearly the same part at both. So the glass in the middle holds something that is in neither of the ends. The question of the first page has its answer.

## One jump or four steps {#sec:stb-one-jump}

It makes a difference in the numbers, too. Before Bjerrum the French chemist Job had measured copper with ammonia by its colour. He assumed what the short equation says: the bare ion, the ion with four, and nothing between. He found $\beta_4$ to be about $2 \times 10^{11}$. From the four steps comes $2.1 \times 10^{13}$ [@bjerrum1932].

That is a factor of a hundred, for the same metal and the same ligand. Bjerrum names the reason: the assumption of one jump. With a wrong *equation* no care in the measuring helps.

::: figure fig:stb-one-jump {fig=i2-10-one-jump-or-four width=1}
The share of copper with four ammonia, if there is one jump and if there are four steps, both with $\beta_4 = 2.1 \times 10^{13}$. With one jump the curve is far too steep, and it comes too early.
:::

How could one notice it, without knowing the steps? Take a second glass. From *one* glass a constant always comes out, whatever equation you use. The arithmetic cannot refuse. With the wrong equation the next glass gives another number, and the one after it a third. So do not ask if you can compute a constant. Ask if it stays the same when you change the amounts.
