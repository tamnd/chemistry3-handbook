---
title: Looking into the Reactor
---

So far we know who waits from the way the speed changes. That is like knowing from the noise behind a door how many people are in the room. Now we open the door a little and look.

## Two bands say who is there {#sec:cbn-bands}

Infrared light can go through a hot liquid under pressure, if the vessel has the right windows. Carbon monoxide on a metal swallows it in a place where hardly anything else does. So the working liquid shows its rhodium, and little covers it.

What one sees are two strong bands near 2060 and 1990 cm⁻¹. They belong to the square ion [@griffinthesis1997]. The same two are there when the ion sits on tiny beads of plastic: 2062 and 1990 [@ivko2022].

::: figure fig:cbn-bands {fig=i3-11-bands-of-the-reactor width=1}
Three stations, drawn from the places of their bands. The heights are not measured. Read the places, and count the bands.
:::

::: example ex:cbn-two-bands-are-cis (Two bands, and how they stand)
*The question.* The ion has two carbon monoxide. Do they stand side by side or opposite each other?

*The number of bands.* Opposite each other they would give one band in the infrared, because the swing in step moves no charge (@prop:cbo-even-and-odd). There are two. So they are not opposite.

*The angle.* It follows from how strong the two bands are (@eq:cbo-cot):

$$\frac{I_\text{in step}}{I_\text{against}} = \cot^2\frac{\theta}{2}.$$

Two equal bands mean 1, and this is $\theta = 90°$. Suppose that the upper band is 10 percent weaker than the lower one. Then $\cot^2(\theta/2) = 0.9$ and $\theta = 93°$. If it is 10 percent stronger, the angle is 87°.

*The kind of metal.* The middle of the two bands is $(2062 + 1990)/2 = 2026$. That is 117 below free carbon monoxide with 2143. The metal gives a lot back (@sec:cbo-give). A rhodium with the oxidation number III could not do that.

*Look back.* Three questions, two numbers: how many, how they stand, how rich the metal is. And the reaction kept running while somebody looked.
:::

Look at the acetyl complex in @fig:cbn-bands. It has two carbon monoxide on the metal, too, but there is only one band, at 2088. So here the two stand opposite. The second band, at 1694, is no carbon monoxide on a metal. It is the C=O of the acetyl group.

## Seen for a moment {#sec:cbn-moment}

Now the methyl complex. In ordinary runs nobody finds it, and you know the reason from @ex:cbn-one-in-a-hundred: it goes a hundred times faster than it comes, or more.

::: figure fig:cbn-one-goes {fig=i3-11-one-goes-one-comes width=1}
What an instrument sees at 25 °C when the square meets iodomethane and there is no carbon monoxide. Computed for 1 mol/L in dichloromethane. One band goes, one comes, and the third line is a hundred times too low to see.
:::

After four hours half of the square is gone, and there is as much acetyl complex as square is missing. It looks as if the one became the other in a single step. Do not trust this look. *A station that is left much faster than it is reached leaves no trace in such a graph.*

What would you do to see it? You cannot make it leave more slowly. But you can bring it in faster: with so much iodomethane that there is nothing else in the flask.

::: figure fig:cbn-moment {fig=i3-11-seen-for-a-moment width=1}
How the methyl complex was found. It has two bands, but one of them hides under a strong band of the square. Only the other one stands free.
:::

That is what the group in Sheffield did. The methyl complex has bands at 2104 and 2060. The square has 2059 and 1988 in the same kind of liquid. So one of the two is hidden for good, and the whole case rests on a small bump at 2104. A single small bump can be anything. So they looked for more witnesses [@griffinthesis1997].

- *Its amount.* While the reaction ran, the bump followed the square: about one part in a hundred.
- *Another method.* In the cold the carbon-13 signals fit the same molecule, with the two carbon monoxide side by side.
- *A relative.* Iridium makes the same complex, and there it is so lasting that one can keep it in a bottle. Its bands have the same pattern, at 2098 and 2045.

A thing that three witnesses describe in the same way is there.

You can also ask whether the bands lie where they should. The middle of 2104 and 2060 is 2082. The middle for the square is 2024. The step up by 58 is what the loss of two electrons does: rhodium(III) gives less back, and the carbon monoxide gets stiffer.

## One row further down {#sec:cbn-iridium}

Iridium stands under rhodium. It makes the same square ion, and the square takes iodomethane in the same way. In dichloromethane at 25 °C the constant is 67 times as large (@fig:oxa-two-lines).

If the first door was the slow one, then iridium must make acid 67 times as fast. Do you agree?

Monsanto had tried it, and it was slower (@sec:mtl-three-metals). So look into the reactor again. The bands are at 2098 and 2045. The square of iridium would have them at 2046 and 1968. *This is the methyl complex* [@griffinthesis1997]. With rhodium it was one in a hundred. With iridium it is nearly everything.

::: figure fig:cbn-two-hills {fig=i3-11-rhodium-against-iridium width=1}
The same stations and two hills. The height of the first pass is known for both metals. For the other passes only the order is known. The highest pass has moved.
:::

The first door is wide open now, and all the metal stands before the second. Iridium holds the methyl group more firmly than rhodium does. So methyl does not like to move over, and a turn takes its time here.

*A catalyst is as fast as its slowest step. When you make this step faster, another one becomes the slowest.* If you ever hear that somebody has made "the" step a hundred times faster, ask how much faster the whole became.

## What the waiting complex needs {#sec:cbn-needs}

The orders have changed with the metal. The speed with iridium does not care about iodomethane. It *rises* with the pressure of carbon monoxide, and it *falls* when there is more free iodide [@griffinthesis1997]. Read this with the sentence of Chapter 10: a carbon monoxide must come to the waiting complex, and an iodide must leave it, until the highest pass is reached.

So the path that fits is this. The methyl complex loses an iodide. A carbon monoxide takes the place. Now three of them sit on the metal, and there is no charge: $\ce{[CH3Ir(CO)3I2]}$. *From here* methyl moves over.

::: derivation der:cbn-iridium (A share that does the work) {lean="none: a balance and a sum, with the lines given in full"}
Call the waiting complex B and the one with three carbon monoxide T. Between them there is a balance:

$$\mathrm{B} + \ce{CO} \rightleftharpoons \mathrm{T} + \ce{I-}, \qquad \frac{[\mathrm{T}]}{[\mathrm{B}]} = K\,\frac{[\ce{CO}]}{[\ce{I-}]} = x.$$

Methyl can move in both, with the constants $k_\mathrm{B}$ and $k_\mathrm{T}$. All the metal is in B or T. So B has the share $1/(1+x)$, T has the share $x/(1+x)$, and

$$\text{rate} = [\mathrm{Ir}]\,\frac{k_\mathrm{B} + k_\mathrm{T}\,x}{1+x}.$$ {#eq:cbn-iridium}

As long as T is rare and still does nearly all the work, this becomes

$$\text{rate} = k_\mathrm{T}K\,\frac{[\mathrm{Ir}][\ce{CO}]}{[\ce{I-}]}.$$

This is order one in carbon monoxide and minus one in iodide.
:::

For a long time T was a guess. A thesis of 1997 still says that nobody ever saw it [@griffinthesis1997]. In 2004 Haynes, Maitlis and others found it, with infrared light under pressure and with a magnet. And they measured the two constants: at 85 °C methyl moves about 700 times faster in T than in B [@haynes2004].

Why should that be? In B two carbon monoxide share what the metal gives back. In T there are three, and an iodide that pushed is gone. So each carbon monoxide gets less, its carbon atom stays poorer in electrons, and methyl, which brings a pair, finds a better place to go. The authors computed it, and this was the main reason that they found.

::: example ex:cbn-rare-neutral (One in seven hundred)
*The question.* How much of the iridium has to be T so that the whole goes twice as fast as B by itself?

*Work it out.* Let $f$ be the share of T, and take the speed of B as 1. The whole is $(1-f) + 700f = 1 + 699f$. It is 2 when $f = 1/699 = 0.0014$. That is 0.14 percent.

*Go on.* With $f = 1$ percent the whole is $1 + 6.99 = 8.0$ times as fast.

*In energy.* A factor of 700 at 85 °C is $RT\ln 700 = 8.314 \times 358 \times 6.55 = 19.5$ kJ/mol. The paper says 20.

*Look back.* An instrument that sees one part in a hundred would show you nothing but B. And seven eighths of the acid would come from something that you do not see. For the red complex of Chapter 10 it was the same (@prop:hyg-seen-is-not-active).
:::

## A helper that takes iodide {#sec:cbn-promoter}

Now you can design a helper yourself. What must it do?

It must take iodide away. A thing that makes a reaction with a catalyst faster and does no work of its own is called a *promoter* (@def:hab-promoter). With iridium the plants use ruthenium. A ruthenium with carbon monoxide and iodine, without a charge, has room for one more iodide.

::: figure fig:cbn-promoter {fig=i3-11-promoter-takes-iodide width=1}
The second metal takes an iodide, and a place on iridium is free for a carbon monoxide. Later the iodide goes back into the loop outside. The second metal makes no bond between two carbon atoms.
:::

The same paper has a list that reads like a test of this idea [@haynes2004].

| Added to iridium | What it does | Can it take an iodide? |
| --- | --- | --- |
| neutral complexes of ruthenium, osmium, tungsten, rhenium | faster | yes |
| the iodides of zinc, cadmium, mercury, gallium, indium | faster | yes |
| ruthenium complexes with a negative charge | nothing | no, they are full |
| salts that bring iodide | slower: a poison | they do the opposite |

You do not need much. Up to one helper for five iridium atoms the gain grows in line with the amount.

And rhodium? Put iodide into @eq:cbn-rate. It is not there. The square waits for iodomethane, and it has no iodide to lose first. So a taker of iodide has nothing to do. Some salts that *bring* iodide were even reported to help rhodium. Why they do is not settled [@griffinthesis1997]. *A helper helps one step. If this step is not the slow one, nothing happens.*

## What less water saves {#sec:cbn-water}

There is a side door in the reactor with rhodium. Sometimes the square does not meet iodomethane but two hydrogen iodide. It gives them two electrons, hydrogen leaves, and rhodium stands beside the wheel with four iodines and the oxidation number III. To come back it needs carbon monoxide and water:

$$\ce{[Rh(CO)2I2]^- + 2HI -> [Rh(CO)2I4]^- + H2}$$
$$\ce{[Rh(CO)2I4]^- + CO + H2O -> [Rh(CO)2I2]^- + CO2 + 2HI}$$

Add the two. Rhodium and hydrogen iodide cancel, and what is left is $\ce{CO + H2O -> CO2 + H2}$. Carbon monoxide has been burnt with water, and there is no acid.

::: figure fig:cbn-less-water {fig=i3-11-less-water width=1}
Two doors for a carbon monoxide. The numbers are those of the process with rhodium: more than 85 of 100 end in the acid.
:::

This explains a number that looks odd. The process with rhodium turns more than 99 percent of the methanol into acid, but only somewhat more than 85 percent of the carbon monoxide [@griffinthesis1997].

And you see why a plant with rhodium cannot do without water. Water brings back the rhodium that went out at the side door. But all this water has to be boiled out of the acid afterwards, and boiling costs steam. With iridium and its helper less water is enough, and fewer by-products are made (@sec:mtl-three-metals). For a molecule that is sold by the million tonnes this is a good reason to change the metal.

::: check chk:cbn-which-metal
@fig:cbn-check-metal shows two reactors, P and Q. In each graph one thing is changed, and the speed at the start is 1.

1. One reactor has rhodium and the other has iridium. Which is which?
2. Name the resting state of each.
3. You have a small amount of a neutral ruthenium complex that can take an iodide. In which reactor do you put it?

::: figure fig:cbn-check-metal {fig=i3-11-check-which-metal width=1}
Two reactors, and two things that somebody turned. Computed.
:::
:::
