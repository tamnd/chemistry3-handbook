---
title: Large and small numbers
---

A bag has 50,000 grains of rice. That is a five and four zeros, and you can read it at once. A drop of water has 1,670,000,000,000,000,000,000 molecules. Can you read this one? Can you type it into a calculator without a mistake?

Nobody can. Counting zeros is boring, and it goes wrong. So we let a small number count the zeros for us.

## A zero is a step {#sec:gra-zeros}

Start with 1 and multiply by ten, again and again: 10, 100, 1000. Each time you get one zero more. On the line in @fig:gra-zeros-as-steps each zero is one step to the right, and all steps have the same width.

::: figure fig:gra-zeros-as-steps {fig=s15-01-zeros-as-steps width=1}
One zero more is one step to the right. The small raised number counts the steps.
:::

We write 1000 as $10^3$ and say "ten to the three". The raised 3 says: three steps from 1, or three zeros. It is called the exponent. Now 50,000 is five times 10,000, so it is $5 \times 10^4$.

The same line goes to the left, too. One step to the left divides by ten: 0.1, then 0.01, then 0.001. @fig:gra-small-numbers-too shows them.

::: figure fig:gra-small-numbers-too {fig=s15-01-small-numbers-too width=1}
Left of 1 the numbers get small. Three steps to the left is a thousandth. The minus sign says "to the left", and not "less than nothing".
:::

So 0.001 is $10^{-3}$, and one grain of rice has $2.0 \times 10^{-2}$ g. A number with a minus in the exponent is small, but it is not negative. No grain weighs less than nothing.

@fig:gra-slide-the-exponent puts seven things on this line. The atom is ten steps to the left of a metre, and the highest mountain is four steps to the right.

::: figure fig:gra-slide-the-exponent {fig=s15-01-slide-the-exponent width=1 interactive=slide-the-exponent}
Seven things on one line of lengths, each at its nearest step: an atom, a virus, a hair, a grain of rice, a child, a football field and the highest mountain [@wikipediavirus2026; @bionumbershair2026; @nadvornikova2018; @wikipediafootballpitch2026; @wikipediaeverest2026]. On the web you slide along the line, and the thing of that size appears.
:::

Think about what the line hides. From the atom to the hair there are six steps, and from the hair to the field there are six again. So a hair is to an atom as a football field is to a hair. On paper both ways are equally long.

## Write it and say it {#sec:gra-write-and-say}

A number in this form has two parts. The first is between 1 and 10, and it says how much. The second is a power of ten, and it says how large. For 1670 you go three steps from 1.67, so it is $1.67 \times 10^3$.

::: figure fig:gra-how-to-say-it {fig=s15-01-how-to-say-it width=1}
Five numbers of this chapter in three ways. The last column has the words that you say aloud.
:::

Look at the number of people in @fig:gra-how-to-say-it. In 2024 it was 8.2 billion [@un2024]. In English a billion is a thousand million, $10^9$. In some other languages a word that sounds the same means a million million. The power of ten means the same thing everywhere. That is one more reason to use it.

On most calculators there is a key for "times ten to the". It is marked EE, EXP or $\times 10^x$. For $5 \times 10^4$ you type 5, then this key, then 4. Do not type a 10 as well, or your number is ten times too large. Try it now with $5 \times 10^4$, and check that 50,000 comes out.

## Multiply by adding steps {#sec:gra-add-steps}

How much is 1000 times 100? Three zeros and two zeros make five zeros. On the line you go three steps and then two more, as in @fig:gra-add-the-steps:
$$ 10^3 \times 10^2 = 10^5. $$
To multiply powers of ten, add the exponents. To divide, take the second exponent away from the first: $10^5 / 10^2 = 10^3$. Going to the left is a step with a minus.

::: figure fig:gra-add-the-steps {fig=s15-01-add-the-steps width=1}
Two sums on the line. Above: three steps and two steps. Below: the mass of all grains in the bag, with four steps to the right and two to the left.
:::

Test it with the rice. There are $5 \times 10^4$ grains, and each has $2 \times 10^{-2}$ g. The first parts give $5 \times 2 = 10$, and the steps give $4 - 2 = 2$. So the mass is $10 \times 10^2$ g, and that is 1000 g. The bag is back.

::: example ex:gra-drop-for-everybody (One drop for everybody)
One molecule of water has a mass of $3.0 \times 10^{-23}$ g. (Chapter 2 tells where this number comes from.) Twenty drops make 1 mL, so one drop has 0.050 g. All 8.2 billion people of the world share one drop of water. How many molecules does each one get?

*Guess.* Write down a number first. Is it less than one? A thousand?

*Solve.* First count the molecules in the drop, by weight:
$$ N = \frac{0.050\ \text{g}}{3.0 \times 10^{-23}\ \text{g}} = 1.67 \times 10^{21}. $$
Then share them:
$$ \frac{1.67 \times 10^{21}}{8.2 \times 10^{9}} = 2.0 \times 10^{11}. $$

*Look back.* Check the steps without a calculator. $10^{21}$ divided by $10^{9}$ is $10^{12}$, and $1.67 / 8.2$ is about 0.2. So $0.2 \times 10^{12} = 2 \times 10^{11}$ is right. Each person gets two hundred billion molecules, from one drop. @fig:gra-drop-shared shows the sharing.
:::

::: figure fig:gra-drop-shared {fig=s15-01-drop-shared width=0.95}
One drop, shared among all people. The two numbers in the boxes are the two steps of the example.
:::

The first step of the example was nothing new. You have weighed all, and you have divided by the mass of one. It is the bag of rice again, only with a grain that nobody can see.

::: check chk:large-and-small-numbers
1. @fig:gra-check-power has two rows of cards. Put the numbers of each row in order, from the smallest to the largest.
2. Write 0.0004 and 730,000 with a power of ten.
3. How much is $2 \times 10^5 \times 3 \times 10^{-2}$?
4. A pupil says: "$10^{-23}$ is negative, so a molecule has less than no mass." What do you tell her?
:::

::: figure fig:gra-check-power {fig=s15-01-check-power width=0.9}
For question 1. The first number on a card can fool you. Look at the steps first.
:::
