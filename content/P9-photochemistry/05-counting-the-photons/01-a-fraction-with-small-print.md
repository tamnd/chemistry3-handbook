---
title: A Fraction with Small Print
---

"The quantum yield is 0.55." This is a sentence that one can read in papers, and it is about as useful as "the price is 12". Twelve what? For how much of it, and when?

## One photon, four yields {#sec:qyd-four-yields}

::: figure fig:qyd-three-views {fig=p9-05-three-views-a-yield width=1}
Three views of a yield. What you see: light goes into a flask, and some of it comes out at the back. What is there: some molecules have taken a photon, and some of these have changed. What we write: a fraction. The photon that passed is in none of the counts.
:::

Let us count with the acetone of the opening. We send light of 248 nm into the thin gas, and we let exactly 100 photons be taken. This many molecules get excited. What do we have afterwards?

The first answer is about *broken molecules*. One group counted all radicals together, compared them with a reference and found 0.98 ± 0.10 for each photon [@khamaganov2009]. So nearly every excited molecule breaks. Of a hundred there are about 98, and it may well be all of them.

The second answer is about *methyl radicals*. In thin gas the same laboratory found 1.42 ± 0.15 for each photon [@khamaganov2007]. More than one! Has one photon broken more than one molecule?

It has not. Look at what happens to the larger piece:

$$\ce{CH3CO -> CH3 + CO}$$

The acetyl radical is hot when it is born. The photon brought 482 kJ/mol, and that is more than the first break needs. A part of the hot pieces falls apart and gives a second methyl radical. So a photon can give one methyl radical or two, and 1.42 lies between them.

The third answer is about *carbon monoxide*, which comes only from the second break. In thin gas it was about 0.45 to 0.5 for each photon [@somnitz2005; @somnitz2009]. The fourth is about *acetyl radicals that stay whole*. This is what the three laboratories of the opening disagree about.

::: example ex:qyd-books-balance (Do the books balance?)
*The question.* Each photon breaks one molecule of acetone. A share $x$ of the acetyl radicals falls apart. How many pieces of each kind are there for each photon, and what do the measured numbers say about $x$?

*Count.* The first break gives one methyl and one acetyl. The second break takes $x$ acetyl away and gives $x$ methyl and $x$ carbon monoxide. So for each photon there are

$$ \ce{CH3}: 1 + x, \qquad \ce{CO}: x, \qquad \ce{CH3CO}: 1 - x . $$

*Put the numbers in.* From methyl, $x = 1.42 - 1 = 0.42$. This leaves $1 - 0.42 = 0.58$ whole acetyl radicals. From carbon monoxide, $x$ is 0.45 to 0.5, and 0.5 to 0.55 stay whole.

*Look back.* Two different counts tell a similar story, and that is comforting. The value 0.37 for whole acetyl would need $x = 0.63$ and 1.63 methyl radicals. That is outside the 1.42 ± 0.15 of this laboratory, though not by far. Keep it in mind for Section 4.
:::

So one flask with one kind of light has at least four yields: 0.98, 1.42, about 0.45, and the disputed one. All four are answers to "what is the quantum yield of acetone at 248 nm?". None of them is wrong, and none of them is an answer until you say *of what*.

## The four words {#sec:qyd-four-words}

::: figure fig:qyd-four-words {fig=p9-05-four-words-of-a-yield width=1}
What stands in the small print. A yield without one of the four words cannot be used by anybody else.
:::

A3 defined the quantum yield for a glow, and there the event was a photon that comes out (@def:glw-quantum-yield). Nothing in that idea needs light at the exit. We write it for any event $x$:

$$ \Phi_x = \frac{\text{number of events } x}{\text{number of photons that were absorbed}} . $$ {#eq:qyd-yield}

The event can be a glow, a change of spin, a molecule that breaks, a molecule of product, or a molecule of the starting substance that is gone. Above and below the line stand numbers of the same sort, molecules and photons. So you may count both in moles, and the yield has no unit. (An old name for a mole of photons is "einstein". You will meet it in old papers, and we do not use it.)

Four words belong to each yield.

*The event.* What was counted? You have seen why this word comes first.

*The wavelength.* A photon of 320 nm brings less energy than one of 248 nm, and acetone breaks much more seldom with it. Section 4 has the numbers. In a liquid many molecules lose the extra energy so fast that the yield is the same over a whole band, but this has to be found out for each of them.

*The photons.* Absorbed ones, and not those that came out of the lamp. The two differ by all the light that passes, and in a thin sample that is most of it.

*The reference.* How were the photons counted? Mostly by comparison with something else. Then its name and its yield belong to the result, for without them nobody can repair the result later.

There is a fifth word that is so obvious that people forget it: how large is the doubt?

## The same flask, three fractions {#sec:qyd-three-fractions}

Now to the word that causes the most trouble, "absorbed".

::: figure fig:qyd-three-fractions {fig=p9-05-three-fractions width=1 interactive=three-fractions}
One flask and three fractions. The width of a stream shows how many photons it has. In the reader you change how strongly the solution absorbs. The share of the photons that were *taken* and that gave product does not change. The share of the photons that were *sent* does.
:::

::: example ex:qyd-one-flask-three-numbers (One flask, three numbers)
*The question.* A lamp sends 2.0 mmol of photons of 450 nm into a solution with the absorbance 0.50. Afterwards there is 0.40 mmol of product, and each mole of product holds 120 kJ more than the substance from which it was made. How good was that? (The numbers are invented.)

*The yield.* The share $1 - 10^{-0.50} = 0.684$ of the light is taken. That is 1.37 mmol of photons. So
$$ \Phi = \frac{\qty{0.40}{}}{\qty{1.37}{}} = \qty{0.29}{} . $$

*For each photon that was sent.* $0.40/2.0 = 0.20$. This number is right too, but it belongs to this flask. With twice as much substance in it, the number would be larger and the molecules would be the same.

*Energy for energy.* The photons that were taken bring $1.37\ \mathrm{mmol} \times 265.8\ \mathrm{kJ/mol} = 364$ J. The product keeps $0.40\ \mathrm{mmol} \times 120\ \mathrm{kJ/mol} = 48$ J of it. That is 0.13. For the light that was sent it is $48/532 = 0.09$.

*Look back.* We have 0.29, 0.20 and 0.13 (or 0.09) for one flask. All four are honest, and each of them can be called "the efficiency" by somebody who sells the flask.
:::

A yield tells you what an excited *molecule* does. The other numbers tell you what a *flask* does. If you want to understand a molecule, take the first one. If you pay for the lamp, take the last one.

## A yield is no efficiency {#sec:qyd-no-efficiency}

::: figure fig:qyd-no-efficiency {fig=p9-05-yield-is-no-efficiency width=0.9}
Four invented experiments with the yield 0.90 in each of them. The product keeps 150 kJ/mol. The share of the photons is the same each time, and the share of the energy is not.
:::

Suppose that nine of ten photons do what you want. Is 90 percent of the energy kept then?

Let each event store the energy $\Delta E$ for a mole. For one mole of photons the yield is $\Phi$, so the energy stored is $\Phi\,\Delta E$. And the light has brought $N_\mathrm{A}E_\mathrm{ph}$, the energy of a mole of photons. The energy efficiency is the one divided by the other:

$$ \text{energy efficiency} = \Phi\,\frac{\Delta E}{N_\mathrm{A}E_\mathrm{ph}} . $$ {#eq:qyd-efficiency}

A blue photon does no more than a red one if both of them only make the event happen. What it brings too much is lost as heat. In @fig:qyd-no-efficiency the yield is 0.90 in all four cases. With light of 254 nm the product keeps 29 percent of the energy, and with light of 600 nm it keeps 68 percent. You know this already from quinine. Its glow has fewer photons *and* smaller photons, and only 42 percent of the energy comes back (@sec:glw-yield).

Can the efficiency be larger than the yield? Only if $\Delta E$ is larger than the energy of the photon. An event that needs more than the photon brings must get the rest from the heat of the neighbours, and this happens seldom when much is missing. So you will nearly always find the efficiency below the yield.

::: figure fig:qyd-check-missing {fig=p9-05-check-what-is-missing width=1}
For @chk:qyd-missing. All four sentences are invented.
:::

::: check chk:qyd-missing
1. In each of the four sentences of @fig:qyd-check-missing at least one word is missing. Which one?
2. Of 100 photons that go into a flask, 40 pass through it. There are 30 molecules of product. What is the yield?
3. The same light gives 1.6 methyl radicals and 0.4 acetyl radicals for each photon that is taken. How many molecules of acetone broke?
:::
