---
title: An Ester, Both Ways
---

You can walk the same road to an ester and away from it. This section goes both ways, first with an acid as the helper and then with a base. The two helpers look like twins, and they end in very different places.

## With an acid as the helper {#sec:acy-with-acid}

Acetic acid and ethanol are both patient. On the ladder an acid and an ester stand on the same step, so nothing pulls either way. And ethanol is a poor partner: it has a lone pair, but it does not push hard. Left to themselves, the two would take years.

A little strong acid changes the scene. Where does its proton go? To the oxygen atom of the C=O, which has the pair that is easiest to reach. Now the carbon atom is much poorer than before, and even ethanol is good enough.

Go through @fig:acy-fischer frame by frame. Before each frame, cover it and ask: which move is next, A or L? Or is it only traffic?

::: figure fig:acy-fischer {fig=o2-05-fischer-frames width=1}
Acetic acid becomes ethyl acetate, with an acid as the helper. Blue comes in, brown goes out, and grey protons are traffic. No frame has an ion with a minus sign at the molecule, because in a strong acid there would be a proton on it at once.
:::

Count what happened to the helper. One proton went on in the first frame, and one came off in the last frame. The acid is there at the end as it was at the start. That is a [[catalyst|catalyst]], and it can only shorten the way. It cannot change where the way ends (@sec:cat-one-side).

Now read the frames from the last to the first. Water comes in, ethanol goes out, and you have the hydrolysis of the ester with acid. There is no new picture to learn. The road is the same, and so is each pass.

Emil Fischer and Arthur Speier described this way to esters in 1895 [@wikipediafischer2026]. It is still in use, because it needs nothing but the two partners and a little acid. It has one fault. It stops half way.

## How much ester? {#sec:acy-share}

You have met this mixture before. In @sec:far-two-thirds of Volume P2, acetic acid and ethanol were left together until nothing changed any more. From one part of each came two thirds of a part of ester. Take the constant from there, $K = 4$, and ask what more alcohol would do.

::: derivation der:acy-ester-share (The share from the constant)
*Start.* One part of acid, $n$ parts of alcohol, no ester and no water. A part can be a mole, and the volume will cancel.

*At the end.* Let $x$ be the share of the acid that has become ester. Then there are $x$ parts of ester, $x$ parts of water, $1 - x$ parts of acid and $n - x$ parts of alcohol.

*Put them in.* Two substances stand above and two below, so the volume cancels:

$$ K = \frac{[\text{ester}][\text{water}]}{[\text{acid}][\text{alcohol}]} = \frac{x^2}{(1-x)(n-x)} $$ {#eq:acy-share}

*The case of equal parts.* For $n = 1$ the right side is the square of $x/(1-x)$. So $x/(1-x) = \sqrt K$, and

$$ x = \frac{\sqrt K}{1 + \sqrt K} $$

With $K = 4$ this is $2/3$, as measured.

*The general case.* Multiply out and sort by powers of $x$:

$$ (K-1)\,x^2 - K(n+1)\,x + Kn = 0 $$

It is an equation of the second degree. Take the solution that is not larger than 1, because nobody can get more ester than there was acid.
:::

::: example ex:acy-more-alcohol (Two, five and ten parts of alcohol)
*How much of the acid becomes ester with 1, 2, 5 and 10 parts of ethanol?*

*Guess first.* With two parts, will it be 100 %? With ten?

*Two parts, $K = 4$.* The equation is $3x^2 - 12x + 8 = 0$. Its solutions are $x = 0.845$ and $x = 3.15$. The second one is impossible.

*All four.*

| Parts of alcohol | 1 | 2 | 5 | 10 |
| ---------------- | ---: | ---: | ---: | ---: |
| share with $K = 4$, % | 67 | 85 | 94 | 97 |
| share with $K = 1$, % | 50 | 67 | 83 | 91 |

*What it means.* The first extra part gives 18 points more. The last five parts together give 3. You pay more and more for less and less.

*Check.* Put $x = 0.845$ into @eq:acy-share: $0.714/(0.155 \times 1.155) = 3.99$. Good.
:::

::: figure fig:acy-share-of-ester {fig=o2-05-share-of-ester width=1}
The share of the acid that becomes ester, against the parts of alcohol for one part of acid. The two lines are computed. The dots were measured in the nineteenth century, and Nernst printed them in 1904 [@nernst1904, p. 449].
:::

The dots in @fig:acy-share-of-ester are the old measurements from Volume P2. They lie close to the line for 4, and none was used to make it.

## Two ways to push {#sec:acy-push}

A factor of four is no strong opinion. So a small push is enough to move this balance, and there are two ways to give it.

The first one you have done: *more of one partner*. It takes the cheaper one of the two. The second way is better, and it needs no extra partner at all: *take one product away*. If the water leaves, the mixture is no longer at rest, and more ester forms to replace it. When nearly all the water is gone, nearly all the acid has become ester.

::: figure fig:acy-water-leaves {fig=o2-05-why-the-flask-loses-water width=1}
Two mixtures with the same start. In the left one everything stays together, and the reaction rests at two thirds. In the right one the water goes out, and the ester grows until the acid is nearly used up. The blocks are computed with K = 4.
:::

And if you want the ester to go, and not to come? Then do the opposite, and give it much water. The same constant and the same acid now lead back to acid and alcohol. One flask, one catalyst, two directions: you decide with the amounts.

Move the two sliders in @fig:acy-push. Which one is more use when $K$ is small, and which one when $K$ is large?

::: figure fig:acy-push {fig=o2-05-push-the-ester width=1 interactive=push-the-ester}
The share of ester for parts of alcohol from 0.5 to 20 and a constant from 0.1 to 10. The four blocks show what is in the mixture at the end.
:::

## With a base there is no way back {#sec:acy-with-base}

Now the other twin. Hydroxide is no catalyst that goes on and comes off. It is a partner, it comes in, and it stays in the product.

::: figure fig:acy-base-ends-it {fig=o2-05-base-ends-it width=1}
Ethyl acetate and hydroxide. The first two steps go both ways. The third one goes one way only, because the acid gives its proton to a strong base. No frame has a plus sign at an oxygen atom, for in a base nothing keeps an extra proton.
:::

The first two frames of @fig:acy-base-ends-it are the road that you know, A and then L. What comes out of move L is acetic acid, and beside it stands an ethoxide ion, a strong base. You do not have to ask what those two will do. The proton goes over, and it does not come back.

How sure is "does not come back"? Take the numbers. Acetic acid has 4.76 and ethanol has 15.9, so the constant of the third step is $10^{11.1}$, a hundred thousand million. What remains is an acetate ion. It stands on the lowest step of the ladder, and ethanol has no chance with it.

Remember the question that was left open in @sec:acy-two-hills. In the middle, hydroxide is the better leaving group, so many of the middles turn back. That costs time, and nothing else. Each molecule that goes through to the acid is caught at once and never returns. After enough time all of them have been caught.

::: example ex:acy-how-far-with-base (How far does it go with a base?)
*What is the constant of ester + hydroxide giving acetate + ethanol? Use $K = 4$ for making the ester, and the table of acids.*

*Go in two steps.* First the ester takes up water. That is the ester reaction backwards, so its constant is $1/4$. With 55 mol/L for the water,

$$ \frac{[\text{acid}][\text{alcohol}]}{[\text{ester}]} = \frac{55}{4}\ \text{mol/L} \approx \qty{14}{mol/L} $$

Then the acid gives its proton to hydroxide. Its constant is $K_\mathrm{a}/K_\mathrm{w} = 10^{14.00 - 4.76} = 10^{9.24}$ in L/mol.

*Multiply.* $14 \times 1.7 \times 10^{9} = 2.4 \times 10^{10}$.

*What it means.* Take equal parts of ester and hydroxide in water. At rest the ratio of what is made to what is left is the root of this number, 150,000. So of 150,000 molecules of ester one is left.

*How good is it?* The 4 was measured in a mixture with little water, and we used it in much water. The answer could be wrong by a factor of a few. With ten powers of ten in hand, this does not matter.
:::

So acid and base differ in this. The acid gives you a balance, and you get your helper back. The base gives you all, and you pay with one hydroxide for each ester bond. That is why we say "with acid as a catalyst", but only "with base".

## Soap {#sec:acy-soap}

Fats are esters too. A fat molecule has one glycerol part with three arms, and at each arm there is an ester bond with a long chain behind it. Three bonds, three hydroxide ions, three cuts (@fig:acy-soap).

::: figure fig:acy-soap {fig=o2-05-soap-is-an-ester-cut width=1}
A fat, cut at its three ester bonds. Glycerol goes away, and three carboxylate ions with long chains are left. These ions are soap. The drawing shows which bond opens, and it is no recipe.
:::

Each piece that comes off is a carboxylate ion with a long tail. Its head likes the company of water, and its tail does not fit in there. This is soap, and Volume E1 tells what it does with a dirty shirt. The hydrolysis of an ester with a base has its old name from here, *saponification*, from the Latin word for soap [@wikipediasaponification2026].

This is a drawing, and nobody makes soap from fat and a strong base at home after this page. A strong base cuts esters wherever it finds them. The outer skin and the front of an eye have no label that says "not for you".

Esters have a better reputation in the kitchen. Look at @fig:acy-fruit, and think of the smell.

::: figure fig:acy-fruit {fig=o2-05-pear-and-pineapple width=1}
Fruit that smells of esters, among other things. Ethyl acetate and 3-methylbutyl acetate belong to the smell of pears, and ethyl butanoate to that of pineapples [@wikipediaester2026]. Photograph: see the list of pictures.
:::

A ripe fruit is a mixture of dozens of such molecules. All of them have the same C=O with the same neighbour, and a nose tells them apart by the two chains. The page @lab:acy-fruit-smell says more.

::: check chk:acy-which-way
1. @fig:acy-check-way has four aims. For each one choose acid or base, and say what else you would do with the mixture.
2. How much ester do you get from equal parts when $K = 9$? Do it without the equation of the second degree.
3. A friend adds more *acid catalyst* to get more ester. What does he get?
4. Which frame of @fig:acy-fischer would be wrong in a basic solution, and why?
:::

::: figure fig:acy-check-way {fig=o2-05-check-which-way width=1}
For question 1. Four aims, each with what is in the flask at the start.
:::
