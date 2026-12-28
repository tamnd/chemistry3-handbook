---
title: Who steers?
---

You eat three times a day, and your cells work all day and all night. You run up a flight of stairs, and in one second the muscles of your legs use much more ATP than before. And yet the ATP in them does not run out on the way. Nobody sits in the middle of the cell and looks at the numbers. How does it work?

## A tub, not a jar {#sec:nrg-tub}

Look at two vessels in which nothing seems to happen (@fig:nrg-tub). In the closed jar the water stands still because nothing goes in and nothing goes out. In the tub the tap is open and the drain too. The level stands still because just as much goes in as goes out.

::: figure fig:nrg-tub {fig=b1-14-flow-not-balance width=1}
Two levels that do not move. Left, a closed jar at balance: nothing is made and nothing can be taken. Right, a tub with a tap and a drain: a steady flow, and the level stays as long as both are open.
:::

The first is a *balance*. The second is a *steady state* (@sec:mbl-steady). For a station on our map it means that a substance is made as fast as it is used:

$$ \text{rate in} = \text{rate out}, \qquad \text{so its amount does not change.} $$ {#eq:nrg-steady}

From the amounts you cannot tell the two apart. But try to take something out. From the jar at balance you get no work, for $\Delta G$ is zero. The tub can turn a mill. A living cell is a tub: food goes in, CO₂ and heat go out, and all stations on the way have a level that stays more or less. When the tap is closed, the levels run down to the balance. That is a cell which is no longer alive.

Close the tap a little. The level falls. Does it fall to nothing? In a real tub less water presses on the drain, so less runs out, and the level comes to rest lower down. An enzyme does the same as long as its pockets are not full: less substrate, a smaller rate. So most levels in a cell find their new place by themselves. That is the first answer to the question who steers, and it is the cheapest one. But it lets each level go up and down with each change.

## The narrow place {#sec:nrg-narrow}

Ten steps in a row, one after the other. Which one sets the flow? Take the smallest line that shows the problem. A substrate S stands at a fixed concentration $s$. A first enzyme makes A from it, and a second enzyme turns A into the product:

$$ \text{S} \rightleftharpoons \text{A} \to \text{P}, \qquad r_1 = e_1\Big(s - \frac{a}{K}\Big), \qquad r_2 = e_2\,a. $$ {#eq:nrg-two-steps}

Here $e_1$ and $e_2$ stand for the amounts of the two enzymes, and $a$ is the concentration of A. The first step can go back, the second cannot. In the steady state both rates are equal, and that is the flow $J$. Solve for $a$, and you get

$$ J = \frac{s}{\dfrac{1}{e_1} + \dfrac{1}{K e_2}}. $$ {#eq:nrg-flow}

It has the form of a current through two resistors in a row. Each step has its own resistance, and they add.

::: example ex:nrg-narrow (Twice as much of one enzyme)
In our small line $s = 1$, $e_1 = 1$ and $Ke_2 = 9$, in units of the model. What happens to the flow if the cell makes twice as much of the first enzyme? And of the second?

*Solution.* Before: $J = 1/(1 + 1/9) = 0.90$. With twice as much of the first one: $1/(0.5 + 0.111) = 1.64$, that is 82 percent more. With twice as much of the second one: $1/(1 + 0.056) = 0.95$, that is 5 percent more.

*Check.* If you double both, the flow must double: $1/(0.5 + 0.056) = 1.80$. It does.
:::

::: figure fig:nrg-narrow {fig=b1-14-narrow-place width=0.95}
The flow against the amount of one enzyme, the other one unchanged. More of the enzyme at the narrow place helps much at first and less later, because then the other step is the narrow one. Computed from the small model.
:::

So there is something like a narrow place. It is the step with the largest resistance, and it is mostly one of the few that fall far in $\Delta G$. But look at @fig:nrg-narrow once more. If you widen it, the narrow place moves to another step. In real lines with ten or twenty steps the resistance is spread over several of them. "*The* slow step" is a good first word and a bad last one.

## The product slows its own beginning {#sec:nrg-feedback}

A cell could change the amount of the enzyme. It does that too, but a new enzyme has to be built first, residue by residue, and an old one has to be taken apart. There is a faster way. The enzyme stays, and a small molecule sits down on it and slows it. Which molecule? The best one is that of which there would be too much.

::: definition def:nrg-feedback (Feedback inhibition) {lean="none: a definition, with nothing to prove"}
In **feedback inhibition** the product at the end of a path is an inhibitor of an enzyme at its beginning. When there is much of the product, less of it is made.
:::

The first well-known case is the amino acid isoleucine. Bacteria make it from threonine in five steps. In 1956 Edwin Umbarger reported that isoleucine slows the *first* enzyme of the five, the one that takes threonine [@umbarger1956]. The steps in between do not feel it at all (@fig:nrg-loop).

::: figure fig:nrg-loop {fig=b1-14-brake-loop width=1}
Five steps from threonine to isoleucine. The last product sits down on the first enzyme, in a place of its own beside the pocket. Then this enzyme works more slowly, and nothing piles up in between.
:::

Isoleucine looks a little like threonine, but it does not sit in its pocket. It has its own place on the enzyme, and there it holds the enzyme in a slower shape [@wikipediathreoninelyase2026]. You know both parts of this. An inhibitor with another place was in Chapter 9, and a seat that changes the shape of the others was in Chapter 6 (@def:hbn-allosteric). The enzyme does not know what isoleucine is good for. It has a place in which this molecule fits, and that is all.

The sugar line has such a brake at its first step too. Glucose phosphate slows the enzyme that makes it [@wikipediaglycolysis2026]. When the next stations are full, no more sugar gets a phosphate, and no ATP is spent on it.

## What a brake does {#sec:nrg-brake}

Does a brake make the flow small? That is only half of it. Let us compute. A product P is made at a rate that falls when there is much P, and it is used at a rate that grows with P:

$$ \text{made: } \frac{2}{1 + P^h}, \qquad \text{used: } kP. $$ {#eq:nrg-brake}

This is a model with units of its own: $P = 1$ is the normal level, and at the start $k = 1$. The number $h$ says how steep the brake is. It is a Hill number (@def:hbn-hill-number). For the comparison there is a line without a brake, which always makes 1.

::: example ex:nrg-brake (The use falls to one half)
The cell suddenly needs only half as much, so $k$ goes from 1 to 0.5. Where does $P$ come to rest without a brake, and where with a brake of $h = 4$? What is the flow then?

*Solution.* Without a brake 1 is still made, so $0.5P = 1$ and $P = 2$. The product doubles, and the flow stays at 1. With the brake
$$ \frac{2}{1 + P^4} = \qty{0.5}{}P, \qquad \text{so} \qquad P + P^5 = 4 . $$
Try 1.2: $1.2 + 2.49 = 3.69$, too small. Try 1.25: $1.25 + 3.05 = 4.30$, too large. $P = 1.23$ is the place. The flow is $0.5 \times 1.23 = 0.61$.

*Check.* In the rate with the brake $2/(1 + 1.23^4) = 0.61$ comes out again.
:::

::: figure fig:nrg-with-without {fig=b1-14-with-and-without-brake width=1 interactive=strong-and-weak-brake}
The product against time, when the use falls to one half at time 2. Without a brake it doubles. With a brake of $h = 4$ it rises by 23 percent and stops. Computed from the small model. In the reader you change the use and the brake.
:::

Look at what the brake has done. The level has stayed nearly where it was, and the *flow* has followed the need. Without a brake it is the other way round. The flow stays, and the level runs away. So the brake is less a thing for stopping than a thing for *matching*.

The same line works in the other direction. When the use doubles, $k = 2$, the product falls only to 0.75, and the flow goes up to 1.51. Who pressed the pedal? Nobody. There was less P, so fewer enzymes had one on them.

| Brake | $P$ at half use | flow | $P$ at double use | flow |
| -------------- | ----------: | ----------: | ----------: | ----------: |
| none | 2.00 | 1.00 | 0.50 | 1.00 |
| $h = 1$ | 1.56 | 0.78 | 0.62 | 1.24 |
| $h = 2$ | 1.38 | 0.69 | 0.68 | 1.36 |
| $h = 4$ | 1.23 | 0.61 | 0.75 | 1.51 |

Table: The model at half and at double use. A steeper brake holds the level better and lets the flow follow better. Computed.

No brake holds the level *exactly*. It must move a little, because the movement is the signal. If the level did not rise, the enzyme would have no reason to slow down.

## Which step gets the brake? {#sec:nrg-which-step}

Our map has many steps. A brake stands well at a step with three properties.

- *It is the first one of its own line.* What comes after it leads to this product and to nothing else. Behind the brake nothing piles up, and in front of it stands a substance with other roads to go.
- *It falls far.* A step near its balance runs in both directions, and a little less enzyme does not change much there. The three falls of @fig:nrg-ten-steps are the ones with brakes [@wikipediaglycolysis2026].
- *It has its own enzyme, which is not used on the way back.* So a cell can brake the taking apart and leave the building free. That is why the two ways in @fig:nrg-down-up do not use all the same steps.

Now you can also say how ATP steers. Much ATP slows an early step of the sugar line. AMP makes it faster, and there is AMP where much ATP has been spent [@wikipediaglycolysis2026]. A cell that spends coins gets more of its enzymes to work on new ones. That is the answer to the stairs. In your legs the use of ATP jumps up, ADP and a little AMP appear, and with them the road is open.

::: check chk:who-steers
1. @fig:nrg-check-demand shows the same product in two cells. At time 3 its use changes, in the same way in both. Does the use rise or fall? Which of the two lines has a brake?
2. Two stations stand still for an hour. How do you find out whether they are at balance or in a steady flow?
3. A cell makes ten times as much of the enzyme of step 7, which is close to its balance. What do you expect for the flow?
4. Someone says: "A brake keeps the product at exactly the same level." Why can this not be true?
:::

::: figure fig:nrg-check-demand {fig=b1-14-check-demand-rises width=0.9}
For check question 1. The product before and after a change, in cell V and in cell W. Computed from the small model.
:::
