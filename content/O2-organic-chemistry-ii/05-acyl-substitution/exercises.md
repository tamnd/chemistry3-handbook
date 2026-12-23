---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. The next table has constants of hydrolysis in water at 25 °C, from the tables of 1978 [@mabey1978]. The problems call it *the table of constants*. A dash means that no part for water was found. A year has \qty{3.16e7}{s}.

| Compound | $k_\mathrm{A}$, L/(mol s) | $k_\mathrm{N}$, 1/s | $k_\mathrm{B}$, L/(mol s) | $k_\mathrm{h}$ at pH 7, 1/s |
| ------------------ | ---: | ---: | ---: | ---: |
| ethyl acetate | 1.1 × 10⁻⁴ | 1.5 × 10⁻¹⁰ | 0.11 | 1.1 × 10⁻⁸ |
| propan-2-yl acetate | 6.0 × 10⁻⁵ | - | 0.026 | 2.6 × 10⁻⁹ |
| *tert*-butyl acetate | 1.3 × 10⁻⁴ | - | 0.0015 | 1.6 × 10⁻¹⁰ |
| phenyl acetate | 7.8 × 10⁻⁵ | 6.6 × 10⁻⁸ | 1.4 | 2.1 × 10⁻⁷ |
| acetamide | 8.4 × 10⁻⁶ | - | 4.7 × 10⁻⁵ | 5.6 × 10⁻¹² |
| N-methylacetamide | 3.2 × 10⁻⁷ | - | 5.5 × 10⁻⁶ | 5.8 × 10⁻¹³ |

## First steps

::: exercise exr:acy-name-the-moves {level=1 kind=context}
**Name the moves.** Four reactions. For each one write the word of the moves, draw the tetrahedral intermediate, and say which group leaves.

- *(a)* benzoic anhydride and ethanol give ethyl benzoate and benzoic acid
- *(b)* ethyl acetate and ammonia give acetamide and ethanol
- *(c)* acetamide and hydroxide give an acetate ion and ammonia
- *(d)* a link of a polyester and water give an acid and an alcohol
:::

::: exercise exr:acy-does-it-go {level=1 kind=context}
R is any chain. Use the ladder (@fig:acy-ladder) and say for each pair: down, up, or on the same step.

- *(a)* thioester + alcohol → ester + thiol
- *(b)* amide + alcohol → ester + ammonia
- *(c)* anhydride + water → two acids
- *(d)* ester + another alcohol → another ester + the first alcohol
- *(e)* carboxylate + thiol → thioester + hydroxide

For one of them the ladder has no answer. Which one is it, and what could you do in the laboratory to get what you want all the same?
:::

::: exercise exr:acy-times {level=1 kind=computation}
- *(a)* Compute the half-life of phenyl acetate, of propan-2-yl acetate and of N-methylacetamide at pH 7. Choose the unit so that a reader can imagine it.
- *(b)* Ethyl butanoate has $k_\mathrm{h} = \qty{3.8e-9}{1/s}$. Which part of it is left after one year in water of pH 7?
- *(c)* A substance is half gone in 14 hours. What is its constant?
:::

::: exercise exr:acy-link-and-unit {level=1 kind=context}
Three chains are written in one line, and the dots mean that they go on.

- *(a)* $\cdots\,\ce{O-CH2-CO-O-CH2-CO-O-CH2-CO}\,\cdots$
- *(b)* $\cdots\,\ce{NH-(CH2)5-CO-NH-(CH2)5-CO}\,\cdots$
- *(c)* $\cdots\,\ce{O-CH2CH2-O-CO-(CH2)4-CO-O-CH2CH2-O}\,\cdots$

For each one: is the link an ester or an amide? What is the unit, or what are the two units? What do you get when water opens all links? Which chain would you choose for a rope, and which one for a thread that must go away?
:::

## Two ideas at once

::: exercise exr:acy-marked-oxygen {level=2 kind=context views=true}
In methyl benzoate the oxygen atom of the C=O is heavy oxygen (@fig:acy-problem-mark). The ester stands in water with hydroxide. After some time one stops, and a part of the ester is left.

- *(a)* Draw three things side by side: what the eye sees in the flask, the particles with their marks at the moment of the stop, and the equations with all steps that go both ways.
- *(b)* Where can the marked atom be at the stop? Name each kind of molecule or ion that can carry it.
- *(c)* Can methanol carry the mark?
- *(d)* Suppose that the hydroxide has the mark, and not the ester. Can the ester that is left over carry the mark now?
:::

::: figure fig:acy-problem-mark {fig=o2-05-problem-marked-oxygen width=1}
For @exr:acy-marked-oxygen. The filled dot is heavy oxygen. The two groups in frames are for your answer.
:::

::: exercise exr:acy-judge {level=2 kind=context}
**Judge three drawings.** @fig:acy-problem-judge has three drawings of one step. Ethanol comes to acetic acid, and a strong acid is in the flask. One drawing is right.

- *(a)* Which one? Say for each of the others what is wrong, in one sentence.
- *(b)* In one of the wrong drawings the arrows are right, and only the flask is wrong. In which kind of flask is this partner at home? Why would the step still not happen there with acetic acid, and with which compound would it?
- *(c)* What is the next step after the right drawing: A, L, or traffic?
:::

::: figure fig:acy-problem-judge {fig=o2-05-problem-three-drawings width=1}
For @exr:acy-judge. Three drawings of the same step in acid.
:::

::: exercise exr:acy-three-from-a-curve {level=2 kind=data}
@fig:acy-problem-curve shows $k_\mathrm{h}$ of an ester that is not in the table of constants, against the pH, on a scale of powers of ten.

- *(a)* Read the constant at pH 1, on the floor, and at pH 9.
- *(b)* Find $k_\mathrm{A}$, $k_\mathrm{N}$ and $k_\mathrm{B}$.
- *(c)* Sea water has a pH of about 8.1. How long is the half-life there?
- *(d)* Compare the three constants with those of ethyl acetate. Which one is nearly the same, and why is that no surprise?
:::

::: figure fig:acy-problem-curve {fig=o2-05-problem-ph-curve width=1}
For @exr:acy-three-from-a-curve. The curve is computed from three constants in the tables of 1978.
:::

::: exercise exr:acy-water-at-the-start {level=2 kind=computation}
*Before you compute.* A mixture of one part of acetic acid and one part of ethanol gives 67 % ester. Now three parts of water are in it from the start. Will the share be a little smaller, or less than half of 67 %?

- *(a)* Write the equation for the share $x$ with $K = 4$, and solve it.
- *(b)* In the old measurements, one part of acid with *two* parts of alcohol gave a share of 0.858. Compute $K$ from this pair. Compare it with 4.
- *(c)* Suppose that the share in (b) is wrong by 0.01, up or down. By how much does $K$ change? Do the same for another old pair, a share of 0.966 with *eight* parts of alcohol. Which mixture is the better one for finding a constant?
:::

::: exercise exr:acy-why-not {level=2 kind=context}
**Why not?** A student has an amide and would like to have the acid chloride. His plan is one line: "Amide + chloride ion → acid chloride. Chloride is a nucleophile, and the word is A L."

- *(a)* Draw the intermediate that he hopes for. The word is right. Where does the plan fail?
- *(b)* He adds a strong acid, so that the nitrogen atom can leave as ammonia. That repairs one fault. Which fault is left? Use the ladder.
- *(c)* What would have to be true for any plan that goes up the ladder?
:::

::: exercise exr:acy-damp-bathroom {level=2 kind=context}
Somebody noticed that the aspirin tablets from a damp bathroom smell of vinegar, while those from the dry kitchen cupboard do not. Both packs were bought on the same day. (Nobody takes such tablets. They go back to a pharmacy.)

- *(a)* Which bond has opened? Name the two pieces. The formula of aspirin is in @fig:acy-opening.
- *(b)* Why does the pack in the kitchen have no smell, although the bond is the same one?
- *(c)* Aspirin is the ester of a phenol. How would the story go with a tablet that has the ester of an ordinary alcohol in it? Use two numbers of the table of constants.
- *(d)* Many tablets are sealed one by one in plastic and metal foil. Give a chemical reason.
- *(e)* A nose finds the acid when only a small part of the tablet has reacted. Does "no smell" tell that a medicine is good?
:::

## For a long evening

::: exercise exr:acy-shape-of-the-v {level=3 kind=derivation}
The constant $k_\mathrm{h}$ depends on the pH by @eq:acy-three-ways.

- *(a)* Show that the lowest point lies at $\mathrm{pH} = 7 + \frac12\log(k_\mathrm{A}/k_\mathrm{B})$, if one measures both constants in the same unit. The part of the water does not come in. Why?
- *(b)* Show that $k_\mathrm{h}$ at this point is $k_\mathrm{N} + 2\sqrt{k_\mathrm{A}k_\mathrm{B}K_\mathrm{w}}$.
- *(c)* Test both with ethyl acetate and with acetamide.
- *(d)* When does a curve have a flat floor? Find the width of the floor in units of pH, from the points where the water does as much as the acid, and as much as the base. Do it for phenyl acetate.
:::

::: exercise exr:acy-marked-share {level=3 kind=derivation}
An ester with a marked C=O stands in much water without a mark. Each time that a partner has come in, the intermediate can go forward and lose the alcohol, or go back and lose one of its two like oxygen atoms. Suppose that both hills are equally high, so that one half goes forward and one half goes back. Suppose also that the proton moves fast between the two oxygen atoms.

- *(a)* Of 100 intermediates, how many become acid, how many become ester with the mark, and how many ester without it?
- *(b)* Let $k_1$ be the constant for coming in. Find the constant for the loss of ester, and the constant for the loss of *marked* ester.
- *(c)* Show that the share of marked molecules in the ester that is left is $\sqrt f$, where $f$ is the part of the ester that is left.
- *(d)* One half of the ester is gone. Which part of the rest still has its mark? And when nine tenths are gone?
- *(e)* In an experiment one finds *more* mark than this. Which hill is the higher one?
:::

::: exercise exr:acy-jumper {level=3 kind=estimation}
How many of its links has a woollen jumper lost in a hundred years?

- *(a)* First suppose that wool behaves like N-methylacetamide in water of pH 7. Which part of the links is open after a hundred years? How many links is that in a jumper of 400 g? One unit of a protein chain has about 110 g/mol.
- *(b)* For the links in a chain of amino acids another measurement gives a half-life of 350 to 600 years at 25 °C [@wikipediapeptide2026]. Do (a) again with it.
- *(c)* The two answers differ by a factor of about 80. Find two reasons why a model molecule and a chain could differ so much.
- *(d)* The jumper is dry most of the time. What does this do to both answers?
:::

::: exercise exr:acy-ring-ester {level=3 kind=context views=true}
A molecule has an acid group at one end of a chain of fifteen carbon atoms, and an $\ce{OH}$ at the other end. It can bite its own tail: the $\ce{OH}$ comes to its own C=O, water leaves, and a ring with an ester in it is there (@fig:acy-problem-ring).

- *(a)* Draw three things: the ring with its ester, the energy profile with two hills for its opening by hydroxide, and the equation with acid as the catalyst, both ways.
- *(b)* Ethyl acetate in water makes two molecules out of one ester. How many does the ring make?
- *(c)* A solution with a little acid has come to rest. Now you add the same volume of water. What happens to the share of ester for ethyl acetate, and what happens for the ring?
- *(d)* In a concentrated mixture with little water the open molecules do something else. What do they make?
:::

::: figure fig:acy-problem-ring {fig=o2-05-problem-ring-ester width=1}
For @exr:acy-ring-ester. The open molecule and the ring. Each corner is a carbon atom.
:::

::: exercise exr:acy-gone-in-a-year {level=3 kind=data}
On paper, choose the link for a plastic that is to fall apart in the sea within one year. The chains have 1,000 links. Suppose that the plastic is weak enough to fall apart when one link in ten is open. Sea water has pH 8.1, and we take 25 °C.

- *(a)* Compute $k_\mathrm{h}$ at pH 8.1 for five links: like ethyl acetate, like propan-2-yl acetate, like *tert*-butyl acetate, like phenyl acetate, like N-methylacetamide.
- *(b)* How long does it take until one link in ten is open? Which of the five meet the goal?
- *(c)* A bottle on a shelf must hold for two years. How does this go together with your choice?
- *(d)* A real drink bottle has ester links and lies in the sea for much longer than your number says. Which step is missing in the calculation?
- *(e)* Name two questions that chemistry must answer about the pieces before anybody makes this plastic.
:::
