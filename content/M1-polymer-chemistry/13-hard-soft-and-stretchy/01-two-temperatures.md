---
title: Two temperatures
---

How do you ask a plastic what goes on inside it? A good way is to warm it slowly and to measure how much heat it takes for each degree. The instrument has two small pans on two small heaters. One pan holds a few milligrams of the plastic, and the other one is empty. Both get warmer at the same speed, and the instrument compares the heat that goes into them. The method is called *differential scanning calorimetry*, or DSC. We will say *heat-flow curve* for its result.

## One curve of a bottle {#sec:hrd-one-curve}

@fig:hrd-one-curve-of-heat-flow shows the curve for the polyester of drink bottles, poly(ethylene terephthalate) or PET. The four temperatures and the two amounts of heat were measured in 2019 on a sample that had been melted and cooled before [@jorda2019]. We have drawn the line through them, because we do not have the points of the instrument.

::: figure fig:hrd-one-curve-of-heat-flow {fig=m1-13-one-curve-of-heat-flow width=1}
Heat flow into PET while it gets warmer by 10 °C each minute. Heat into the sample points up. The temperatures and the two areas are measured [@jorda2019]. The shape of the line and the height of the step are drawn by us.
:::

Go along the curve from the left.

- **A step near 75 °C.** Above it the sample needs more heat for each degree than below it. Nothing melts here, because there is no peak. Something has become free to move.
- **A peak downwards near 133 °C.** The sample gives off heat. This is the heat of crystals that form. A solid makes crystals while it gets *warmer*, and this should surprise you.
- **A peak upwards near 248 °C.** The sample takes up heat. The crystals melt.

The step is the *glass transition*, and its temperature has the sign $T_\mathrm{g}$. The last peak is the melting of the crystals, and its temperature has the sign $T_\mathrm{m}$. These two numbers will explain the cup, the bag and the band. Chapter 11 of Volume M4 asks why there is a glass transition at all. Here we take it as a fact that anybody with the instrument can measure.

::: example ex:hrd-heats-of-a-bottle (How much was crystal before?)
The peak downwards gave off 27.6 J for each gram, and the peak upwards took 31.8 J. A gram of PET that is all crystal would need 140.1 J to melt. How much of the sample was crystal at the end, and how much at the start?

At the end, before the melting, the share was $31.8/140.1 = 0.227$, or 22.7 percent. The peak downwards made $27.6/140.1 = 0.197$ of it. So at the start there were only $0.227 - 0.197 = 0.030$, or 3 percent.

The sample had been cooled too fast for its crystals. It got its second chance during the warming.
:::

This simple sum has a weak place. It takes the same 140.1 J/g for crystals that form at 133 °C and for crystals that melt at 248 °C. For a first look this is good enough.

## Not like ice {#sec:hrd-not-like-ice}

Ice has one melting temperature. Below 0 °C all of it is solid, and above it all is liquid. A pure piece of ice that is warmed slowly changes within a small part of a degree.

The crystals of a plastic do not do this. In the curve of the bottle the melting goes from about 225 to 260 °C. The reason is in the crystals: they are thin, and some are thinner than others. A thin crystal has much surface for its volume, and it melts earlier. So one plastic has a whole range, and the number in a table is the top of the peak.

::: figure fig:hrd-ice-against-a-plastic {fig=m1-13-ice-against-a-plastic width=1}
Two peaks of melting on scales of equal width. Left: ice, a narrow peak. Right: the crystals of the bottle, a peak that is 35 °C wide. A drawing with the measured range of PET [@jorda2019].
:::

There is a second difference, and it is larger. A plastic without crystals does not melt at any temperature. Warm a yoghurt cup of polystyrene in your thoughts. At about 95 °C it stops being a hard glass. It gets like leather, then like rubber, then like thick honey, and there is no point at which you could say "now". Its curve has the step and no peak.

## A kink and a jump {#sec:hrd-kink-and-jump}

There is an older way to see the two temperatures. You need no heat flow for it. You need only a good measurement of the volume.

In 1934 Norman Bekkedahl of the National Bureau of Standards in Washington put clean rubber into a glass vessel with a long thin neck and filled the rest with a liquid. When the rubber got smaller or larger, the liquid in the neck moved [@bekkedahl1934]. He cooled the rubber, warmed it again, and read the height. @fig:hrd-volume-against-temperature has the result as straight lines.

::: figure fig:hrd-volume-against-temperature {fig=m1-13-volume-against-temperature width=1 interactive=cool-the-chain}
The volume of rubber against the temperature. The volume at 0 °C without crystals is 1. The upper line has a kink at −72 °C. The lower line is rubber with crystals, which jumps back to the upper line between 6 and 16 °C. Lines computed from the measured slopes and changes [@bekkedahl1934].
:::

The upper line is rubber that was cooled at a normal speed. It has a *kink* at about −72 °C. Above the kink the rubber shrinks by 0.00067 of its volume for each degree, and below it by only 0.00020. The volume does not jump. Only the slope changes.

The lower line is rubber that has been kept cold for a long time. Crystals have formed in it, and it is denser. When it gets warm, the crystals melt between 6 and 16 °C, and the volume *jumps* up to the other line.

So a kink means glass transition, and a jump means crystals. The heat-flow curve says the same in another language: a step and a peak.

::: example ex:hrd-expansion (One litre of rubber goes into the cold)
One litre of rubber is cooled from 25 °C to −72 °C and then by the same number of degrees again. How much does it shrink each time?

Both parts are 97 degrees. Above the transition the rubber loses $97 \times 0.00067 = 0.065$ of its volume, about 65 mL. A little below it the number is 0.00020, and in greater cold it is somewhat smaller. So the loss is at most $97 \times 0.00020 = 0.019$, about 19 mL.

The same rubber, the same number of degrees, and less than a third of the change.
:::

## What stops at the kink? {#sec:hrd-what-stops}

Two things happen when a tangle of chains is cooled. All atoms tremble less, and this makes any solid or liquid a little smaller. In a melt there is a second effect. Pieces of a chain, some tens of atoms long, change their places all the time. When it gets colder, they find closer places, and the crowd packs better.

This second motion needs room, and room is what gets lost. Each place that is filled better makes the next change harder. At some temperature the pieces no longer find their places in the time that you give them. From there on only the trembling is left. The packing stays as it was, with its holes in it. Such a frozen crowd is a *glass*.

::: figure fig:hrd-glass-is-not-a-crystal {fig=m1-13-glass-is-not-a-crystal width=1}
Three pictures of chains. Left: a melt, in which pieces change places. Middle: a glass, the same disorder, and only trembling is left. Right: a crystal, where the chains lie in order. A drawing.
:::

Compare the left and the middle panel of @fig:hrd-glass-is-not-a-crystal. You cannot tell them apart in a picture that stands still. A glass is not a new order. It is the old disorder without time to move. Window glass is one example of it, and a yoghurt cup is another one.

This explains two facts that would be strange for a melting temperature.

- **The number depends on the speed.** Cool faster, and the pieces run out of time earlier. Then $T_\mathrm{g}$ is a few degrees higher. So two good laboratories can print two numbers for one plastic.
- **It takes no heat at one fixed temperature.** There is no peak, because nothing leaves a crystal. The sample only needs more heat for each degree above the step, since the pieces that now move take up heat too.

::: figure fig:hrd-cool-the-chain {fig=m1-13-cool-the-chain width=1}
Rubber at five temperatures. The arrows show how far the pieces of a chain get. At −72 °C they have stopped. The panel at −25 °C has crystals in it, because there the rubber had some hours of time. A drawing for the measured temperatures of @sec:hrd-kink-and-jump.
:::

## Crystals need time and warmth {#sec:hrd-crystals-need-time}

Now the strange peak of the bottle has a reason. To build a crystal, a piece of chain must move to its place. This needs two things that work against each other.

It must be *cold enough*, or the crystal does not last. And it must be *warm enough*, or the piece cannot get there. So crystals grow only between $T_\mathrm{g}$ and $T_\mathrm{m}$, and they grow fastest somewhere in the middle.

Bekkedahl saw all of this in one substance. Rubber at 0 °C needed about ten days. Between −35 and −15 °C a few hours were enough. He kept another sample at −50 °C and below for three weeks, and no crystals came. The cold did not help. It had taken the motion away.

::: example ex:hrd-crystals-in-ten-days (Ten days at the freezing point of water)
Rubber without crystals has a density of 0.9217 g/cm³ at 0 °C. In ten days at this temperature its volume gets smaller by 2.65 percent. What is the density then?

The mass does not change, and the volume is $1 - 0.0265 = 0.9735$ of the old one. So
$$ \rho = \frac{\qty{0.9217}{}}{\qty{0.9735}{}} = \qty{0.947}{g/cm^3}. $$

A change of 2.65 percent sounds small. For ten litres of rubber it is more than a quarter of a litre, and the soft lump has become stiff.
:::

The PET of the first curve came out of its melt so fast that it passed the good range in a short time. Then it was a glass with nearly no crystals. During the warming it came into the good range from below, and the crystals grew within minutes. This is the peak downwards.

::: figure fig:hrd-check-read-the-curve {fig=m1-13-check-read-the-curve width=0.95}
Three heat-flow curves, U, V and W. Heat into the sample points up. Invented curves.
:::

::: check chk:hrd-two-temperatures
1. Look at @fig:hrd-check-read-the-curve. Which of the samples has no crystals at any temperature? Which one had many crystals from the start?
2. The third sample has a peak downwards and a peak upwards of the same area. What does this say about the sample before the measurement?
3. A piece of rubber lies at −60 °C for a month. Has it crystals? And after a week at −25 °C?
4. Why is there a kink and no jump in the volume at the glass transition?
:::
