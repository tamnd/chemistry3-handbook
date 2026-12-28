---
title: A second look
---

How does a pocket tell a right letter from a wrong one? Most people say: by the hydrogen bonds. A and T have two of them, G and C have three, and a wrong pair has none or bad ones. Let us test this answer with numbers. It does not survive.

## The shape decides {#sec:rpl-shape}

First, how good must the difference be? The pocket of *E. coli* lets about one wrong letter in 100,000 pass [@fijalkowska2012]. If this came from energy only, the wrong pair would have to be less stable than the right one by

$$ RT \ln 10^5 = \qty{29.7}{kJ/mol} \quad \text{at 37 °C} . $$

Now measure in water, without an enzyme. A short helix with a wrong pair at its end is less stable than one with A and T there. But the difference is only 0.8 to 1.7 kJ/mol [@petruska1988]. This would give one wrong letter for every two right ones! *Where do the other 28 kJ/mol come from?*

From the pocket. Look at the four right pairs, A with T, T with A, G with C, C with G. They have different letters and different hydrogen bonds. But they have the same *outline*, to a tenth of an ångström or two. A pair of G and T can also hold together with two hydrogen bonds. But its outline is another one: the two letters are shifted against each other. In a glass of water the outline counts for little. In a pocket that fits tightly around the pair, it is everything.

::: figure fig:rpl-right-and-wrong {fig=b3-04-right-and-wrong-in-the-pocket width=1}
A right pair and a pair of G and T, laid into the same outline. G and T make two hydrogen bonds, too, but T sticks out on one side and leaves a gap on the other. A drawing with the usual lengths of bonds.
:::

There is a lovely test of this. Chemists built a letter with the *shape* of T, but with no atom that can make a good hydrogen bond. By the first answer it should fail. It does not. A polymerase puts it in opposite A, only 40 times less well than the real T, and it hardly puts it in opposite the other letters [@moran1997]. So the shape does most of the work. Hydrogen bonds help, and they hold the helix together afterwards.

You know this idea. A pocket with a shape, tight and full of charge at the right places, is how each enzyme chooses (@sec:enz-one-hand).

## Back to the end {#sec:rpl-back-to-the-end}

One in 100,000 is good. For *E. coli* it still means 93 wrong letters in each copy. So look at what happens after a wrong letter has gone in.

Its 3′ end does not lie where it should. The oxygen that must attack next is some tenths of an ångström away from its place. You remember from @sec:rpl-arrows that the three atoms must stand in a line. So the next step is slow: 200 times slower after a G opposite T, and up to 2500 times slower after other wrong pairs [@petruska1988]. *The enzyme does not notice the mistake. It stumbles over it.*

And while it waits, something else can happen. A wrong pair at the end opens easily. The last few letters come off the template and swing over to a second place in the same enzyme, some 30 Å away [@freemont1988; @pdb1kln]. There, too, two metal ions stand, but here the partner is *water*. It cuts the last letter off. The end swings back, now one letter shorter, and the first place tries again.

::: figure fig:rpl-end-changes-place {fig=b3-04-end-changes-place width=1}
The end of the new strand in the place that adds and in the place that cuts. The two are 30 Å apart, as far as nine steps of the helix. A drawing.
:::

::: definition def:rpl-proofreading (Proofreading) {lean="none: a definition of a word, with nothing to prove"}
**Proofreading** is the removal of the last letter of a new strand by the copying enzyme itself, in a second place that cuts at the 3′ end, before the next letters go in.
:::

This is why the end must be 3′. Cut a letter off there, and the end is as good as new (@fig:rpl-why-three-prime).

## A race of two rates {#sec:rpl-race}

Now a puzzle. Does the second place look at the letter and ask whether it is right? No! It cuts off *whatever* comes. It cuts right letters, too. Then how can it make the copy better?

Because every end has two roads, and they race. It can go *on*, by taking the next letter. Or it can be *cut*. A right end goes on so fast that it is hardly ever cut. A wrong end stumbles, and it frays as well, so it is mostly cut.

::: figure fig:rpl-race {fig=b3-04-race-of-two-rates width=1}
Two ends and two roads. The width of an arrow stands for the share of the ends that take this road. The numbers are round ones that we chose.
:::

::: example ex:rpl-race (Who wins the race?)
Take round numbers. A right end goes on 1000 times in a second and is cut 50 times in a second. A wrong end goes on once in a second and is cut 99 times.

If two things can happen with the rates $a$ and $b$, the first one happens in the share $a/(a + b)$ of all cases. So of the wrong ends
$$ \frac{1}{1 + 99} = \frac{1}{100} $$
goes on and stays in. The second look makes the copy 100 times better. And of the right ends
$$ \frac{50}{1000 + 50} = \qty{4.8}{}\ \text{percent} $$
are cut for nothing.

*What does this cost?* About one letter in twenty goes in, is cut out and goes in again. For each of them the cell pays a full set of three phosphates.
:::

So a second look is not free. Could the cell have a better one? Make the cutting place ten times faster. Then only one wrong end in 1000 stays. But now a third of the right letters are cut out as well, and the copy takes longer and costs more. *You can buy fewer errors with more waste*, and no cell buys as many as it could.

::: figure fig:rpl-gain-and-loss {fig=b3-04-gain-and-loss width=1}
The errors that stay and the right letters that are lost, when the cutting place gets faster. Both come from the rates of @ex:rpl-race. The dashed line is our enzyme.
:::

How can you tell such a race in a laboratory from a machine that knows right from wrong? Take away the next letter. Then the right end cannot go on either, and now it is cut as well. A machine that knew would leave it.

::: check chk:rpl-faster-scissors
::: figure fig:rpl-check-scissors {fig=b3-04-check-a-faster-pair-of-scissors width=1}
Three enzymes, A, B and C, with their two shares. The axis to the right is the loss of right letters, the axis upwards the errors that stay after the second look.
:::

1. Which enzyme in @fig:rpl-check-scissors has the most active cutting place?
2. Which one has no cutting place at all?
3. A cell copies its DNA with C in place of B. Name one thing that gets better and two that get worse.
:::
