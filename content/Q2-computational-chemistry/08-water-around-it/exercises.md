---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. For a ball with one charge and the radius $r$ in water use $\Delta G = -68\,580/r$ in kJ/mol with $r$ in pm. Two single charges 100 pm apart have 1389.4 kJ/mol in empty space, and $RT = \qty{2.479}{kJ/mol}$. All of this is work on paper.

## First steps

::: exercise exr:sur-double-charge {level=1 kind=computation}
A calcium ion $\ce{Ca^2+}$ with six neighbours has a radius of 100 pm in a crystal [@shannon1976; @shannonpymatgen2023].

- *(a)* What does a ball of this size with one charge gain in water?
- *(b)* And with two charges?
- *(c)* How small would a ball with *one* charge have to be to gain as much as in (b)?
- *(d)* Cut the calcium ion in two: two balls of 100 pm, each with one charge, far apart in water. Which gains more, the two balls or the one ion? Say in one sentence why.
:::

::: exercise exr:sur-good-enough-liquid {level=1 kind=context}
You look for a liquid that holds ions nearly as well as water does, because water freezes at 0 °C and your apparatus stands outside in winter. By the ball of Born, at least 95 percent of the largest possible gain should be there.

- *(a)* Which relative permittivity do you need at least?
- *(b)* Which of these pass: hexane (1.9), acetic acid (6.2), ethanol (24.3)? (The values are from [@wikipediapermittivity2026].)
- *(c)* A chloride ion moves from ethanol into water. How much does the ball still gain, in kJ/mol? Which factor in an equilibrium constant is that?
- *(d)* So is "nearly as good as water" the right verdict on ethanol? Name one thing that the ball does not know.
:::

::: exercise exr:sur-no-dipole {level=1 kind=data}
Benzene has no dipole moment. A friend says, "So a smooth body does not feel it, and its electric part is zero." Look at benzene in @fig:sur-two-parts-of-the-sum.

- *(a)* Is he right? Read the electric part of benzene and compare it with that of butane.
- *(b)* The electrons of the ring sit above and below the flat of the ring, and the hydrogen atoms at the rim are a little positive. Which sign has the wall above the ring, and which at the rim?
- *(c)* Add up all the charges on the wall. What do you get?
- *(d)* Carbon dioxide has no dipole moment either. What do you expect for it?
:::

::: exercise exr:sur-standard-state {level=1 kind=computation}
Methane has $\Delta G_\mathrm{hyd} = \qty{8.4}{kJ/mol}$, from 1 mol/L in the gas to 1 mol/L in water. Three books print 8.4, 16.3 and 26.3 kJ/mol, and all three are right.

- *(a)* Explain 16.3.
- *(b)* The third book begins with 1 bar as well, and it ends in a water in which *every* molecule would be a methane molecule, if the behaviour of a thin solution went on so far. One litre of water has 55.3 moles. Explain 26.3.
- *(c)* A program gives 10.3 kJ/mol for methane. Compute its "error" against each of the three. Which one is an error?
:::

## Two ideas, or a graph

::: exercise exr:sur-two-layers {level=2 kind=derivation}
The first layer of water around an ion cannot turn freely, because the ion holds it. So it answers a further field less than free water does. Make a better sea with two parts: a relative permittivity $\varepsilon_1$ from the wall of the ion at $r$ out to $R$, and $\varepsilon_2$ from there on.

- *(a)* Explain to a friend in three sentences why charging a ball costs half of what two finished charges have.
- *(b)* Show from @eq:sur-born that the space beyond $R$ gives the share $r/R$ of the gain in one smooth body.
- *(c)* Show that the ion in the sea with two parts gains
$$ \Delta G = -\frac{N_\mathrm{A} q^2}{8\pi\varepsilon_0}\left[\left(1-\frac{1}{\varepsilon_1}\right)\left(\frac1r-\frac1R\right) + \left(1-\frac{1}{\varepsilon_2}\right)\frac1R\right]. $$
- *(d)* Compute it for a chloride ion with $r = 181$ pm, $R = 362$ pm, $\varepsilon_1 = 5$ and $\varepsilon_2 = 78.4$. Compare with 379 kJ/mol for one smooth body and with the published 340 and 373.
- *(e)* The permittivity of the first layer is a number that you chose. Which other number of this chapter is of the same kind?
:::

::: exercise exr:sur-radius-from-value {level=2 kind=computation}
The two collections give −500.8 and −464.8 kJ/mol for the fluoride ion, and −372.8 and −340.2 for chloride [@joung2008].

- *(a)* Which radius does the ball need for each of the four values?
- *(b)* The radius of fluoride in a crystal is 133 pm and that of chloride is 181 pm. Which collection fits the plain ball better?
- *(c)* Is this a reason to believe that collection more?
- *(d)* You want the gain of chloride to 4 kJ/mol. How well must you know the radius? Compare it with the length of a $\ce{C-H}$ bond, 109 pm.
:::

::: exercise exr:sur-error-of-k {level=2 kind=computation}
**Guess the error first.** A program with a smooth body gives −15.9 kJ/mol for the hydration of a small ketone that it has never met. Write down an error bar for this number before you go on. Use @sec:sur-trust.

- *(a)* The bar is ±4 kJ/mol. Between which values does the ratio of the concentrations in water and in gas lie?
- *(b)* A plant for clean air needs the ratio within a factor of 1.5. Which error in kJ/mol is allowed?
- *(c)* You have the measured value of the next smaller ketone. How do you use it?
- *(d)* The same program is asked for the ratio of the ketone between water and *oil*. Will the error be smaller or larger? Say what it depends on.
:::

::: exercise exr:sur-alanine-two-media {level=2 kind=data}
Our folder `alanine-in-water` holds four energies for alanine, all by B3LYP-D4/6-31+G\*, in kJ/mol above the form without charges in the same medium.

| The form with two charges | in the gas | in a smooth water (SMD) |
| --- | ---: | ---: |
{{ALAEXROWS}}

- *(a)* Which form is lower in the gas, and which in water?
- *(b)* How much more than the other form does the form with two charges gain in water?
- *(c)* Set the form with two charges free in the gas, at the shape that it had in water. {{ALAEXJUMP}} What does the picture of the walk tell you about a minimum in the gas?
- *(d)* A measured value for glycine, the smallest amino acid, is −30.4 kJ/mol in water [@zwitterion2005]. Compare. Which error bar of @sec:sur-trust would you give to this kind of question?
:::

::: exercise exr:sur-three-or-smooth {level=2 kind=context views=true}
The acetate ion $\ce{CH3COO-}$ is what is left of acetic acid when the proton has gone. Its charge is shared by two oxygen atoms.

- *(a)* Draw what you would see: a glass with this ion in water. What of it tells you that there is a charge?
- *(b)* Draw the particles: the ion and a few water molecules at its oxygen atoms. Which atom of each water molecule points where?
- *(c)* Now draw the same in the smooth view. Which of your lines are left?
- *(d)* Write the formula for the smooth view as a ball with one charge. Which radius do you take, and what does the formula lose?
- *(e)* Decide: a smooth body, or some molecules and a smooth body around them? Say before you compute how many you take and why.
:::

::: exercise exr:sur-methods-paragraph {level=2 kind=context}
**Read the methods paragraph.** It is invented.

"All structures were optimized in the gas phase with B3LYP/6-31G*. Solvent effects were included. The barrier for the attack of the anion is 92.4 kJ/mol, in excellent agreement with the experimental value of 90 kJ/mol. We conclude that the method describes the reaction correctly."

- *(a)* Which four questions about the solvent does the second sentence leave open?
- *(b)* The reaction has an anion. Name two choices in the first sentence that are a risk for it.
- *(c)* Is 92.4 an energy or a Gibbs energy, and with which standard state? How much can this change?
- *(d)* Rewrite the last sentence so that it says what the agreement shows.
:::

## Three stars

::: exercise exr:sur-two-ions-meet {level=3 kind=derivation}
Two balls of 200 pm, one with the charge +1 and one with −1, stand 500 pm apart. @fig:sur-problem-two-charges shows their energy against the distance in three media.

- *(a)* Compute the energy of the pair at 500 pm in empty space, at $\varepsilon_\mathrm{r} = 2$ and in water, each time counted from the two ions far apart *in the same medium*.
- *(b)* Now count everything from the two ions far apart in *empty space*. Show that the pair at a distance $d$ has
$$ E = -\left(1-\frac1{\varepsilon_\mathrm{r}}\right)\frac{N_\mathrm{A}e^2}{4\pi\varepsilon_0 r} - \frac{N_\mathrm{A}e^2}{4\pi\varepsilon_0\varepsilon_\mathrm{r} d}, $$
and compute it for the three media.
- *(c)* How much does the *pair* gain when it goes from empty space into water? Compare it with the gain of two single ions.
- *(d)* An ion pair stands in a fatty liquid beside a drop of water. Where does it fall apart more easily, and which numbers say so?
- *(e)* A real pair of ions in water has a water molecule between them, or none. What does your curve say about this?
:::

::: figure fig:sur-problem-two-charges {fig=q2-08-problem-two-charges width=1}
For @exr:sur-two-ions-meet. Two opposite ions in three media. All energies are counted from the two ions far apart in empty space.
:::

::: exercise exr:sur-charge-is-born {level=3 kind=derivation views=true}
A neutral molecule opens, and at the pass it has +0.8 and −0.8 elementary charges on two balls of 200 pm that just touch.

- *(a)* In a glass: would you expect the reaction to be faster or slower in a liquid that holds charges well?
- *(b)* In particles: draw the pass, and the water molecules at both ends.
- *(c)* In a formula: show that the pass gains $0.64 \times 347.3 \times (1 - 1/\varepsilon_\mathrm{r})$ kJ/mol.
- *(d)* Compute the gain in ethanol ($\varepsilon_\mathrm{r} = 24.3$) and in water, and the factor between the two rates that follows.
- *(e)* In @ex:ipr-factor a reaction of this kind was 340,000 times as fast in water as in ethanol, and that is 31.6 kJ/mol. Which part of it does the ball explain? What is the rest?
:::

::: exercise exr:sur-first-layer {level=3 kind=estimation}
How many water molecules touch a chloride ion? Take the layer from the wall of the ion at 181 pm out to 362 pm (@fig:sur-problem-first-layer). In liquid water each molecule has a room of 0.030 nm³.

- *(a)* Compute the volume of the layer and the number of molecules.
- *(b)* By @ex:sur-where this layer gives 189 kJ/mol. How much is that for each molecule?
- *(c)* The first water molecule at a chloride ion in the gas is held with 59 kJ/mol (@ex:sti-ion-in-water). Give two reasons why (b) is smaller.
- *(d)* Do (a) again with a layer that ends 30 pm earlier, and with one that ends 30 pm later. What does this say about "the number of molecules in the first layer"?
- *(e)* Say in one sentence why the smooth body is a poor picture of this layer, with a number from (a).
:::

::: figure fig:sur-problem-first-layer {fig=q2-08-problem-first-layer width=1}
For @exr:sur-first-layer. The layer between two spheres around a chloride ion, drawn to scale, and one water molecule beside it.
:::

::: exercise exr:sur-same-on-both-sides {level=3 kind=data}
Another model of water is a box full of molecules with fixed charges. The collection FreeSolv holds such computed values beside the measured ones [@freesolvfile2017; @mobley2014], here in kJ/mol.

| Molecule | Measured | Computed |
| --- | ---: | ---: |
| ethane | 7.7 | 10.3 |
| ethanol | −20.9 | −14.2 |
| butan-1-ol | −19.7 | −13.5 |
| hexan-1-ol | −18.4 | −12.6 |

- *(a)* Compute the four errors.
- *(b)* You need only the *difference* between hexan-1-ol and ethanol. How large is the error of the computed difference?
- *(c)* Do the same for ethanol and ethane.
- *(d)* You know the measured value of ethanol and nothing else. Foretell butan-1-ol with the help of the program.
- *(e)* The box is far more costly than a smooth body, and for alcohols it is off by 6 kJ/mol. What does this tell you about the sentence "a full box knows most"?
:::

::: exercise exr:sur-never-met {level=3 kind=context}
A group has built a new solvent model. It has 40 fitted numbers, and they were fitted to 300 measured values. The mean size of the error for these 300 is 2.1 kJ/mol. The group writes, "The new model is accurate to 2.1 kJ/mol."

- *(a)* Why does this number not say how good the model is for your molecule?
- *(b)* Plan a better test with the same 300 values.
- *(c)* A friend cuts the list by drawing lots. Another friend takes out all molecules with a nitrogen atom. Which test is harder, and what does each one tell?
- *(d)* In the harder test the error is 6 kJ/mol. The group wants to write only the number of the easier one. Write the sentence that should stand in the paper.
- *(e)* The model has no molecule with two charges in its list, and you have one. What do you do?
:::
