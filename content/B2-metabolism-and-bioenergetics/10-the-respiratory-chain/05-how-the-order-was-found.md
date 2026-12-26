---
title: How the Order Was Found
---

## Dark lines that come and go {#sec:rsp-bands}

How can anybody know all this? The carriers are too small to see, and they sit in a wall. But the haems have a colour. An empty cytochrome and a loaded one swallow different light.

::: figure fig:rsp-bands {fig=b2-10-bands-of-iron width=1}
What a spectroscope shows. Top, loaded cytochromes: narrow dark bands at 550, about 565 and 605 nm. Bottom, empty cytochrome *c*: one broad and faint band at about 530 nm. The places are from the sources, and the widths and the darkness are our drawing.
:::

In 1884 Charles MacMunn described such bands in the tissues of animals. His discovery was misunderstood, and then it was forgotten [@wikipediakeilin2026]. In the 1920s David Keilin found the bands again. Until then he had worked on insects and parasites. He called the pigments *cytochromes*, the colours of the cell. He sorted them by the place of the band that lies farthest in the red: *a* at 605 nm, *b* at about 565 nm, *c* at 550 nm [@wikipediacytochrome2026]. We still use his letters. (The empty form of cytochrome *c* has its band at 529 nm and nothing sharp at 550 [@sebastiani2025].)

Later he told how he saw what the bands are *for*. One day he had a suspension of yeast in a tube before his spectroscope. He had just shaken it, and the four bands that he knew so well were not there. He wanted to put the tube away. Before he could do it, the four bands suddenly came back. He did it again and again. With each shaking in air the bands went away, and after a few seconds of standing they were there again [@goldhor1966].

*What had he seen?* Think before you read on. Shaking brings in oxygen. Oxygen empties the cytochromes, and empty ones have no sharp bands. Then the yeast uses up the oxygen. Food loads the cytochromes again, and the bands return. In this tube the chain was at work before his eyes.

## Three ways to an order {#sec:rsp-three-ways}

One can see *that* carriers are loaded and emptied. In which order do they stand? There are three ways to find out, and this book uses only them.

**From the potentials.** Measure the potential of each carrier, and put them on the ladder. Electrons fall from the lower number to the higher one.

**From the shares in a steady run.** Let the chain run with much food and enough oxygen. Each carrier is now partly loaded, and its share stays the same. Near the food the carriers are nearly full. Near the oxygen they are nearly empty.

**From a pulse.** Start with all carriers loaded and no oxygen. Let in a little oxygen, and watch who is emptied first.

::: law law:rsp-order (The order of a chain) {evidence=lab:rsp-who-stands-where lean="none: a rule about a chain at work, with its conditions in the text"}
In a chain of carriers at work,

1. electrons go from a carrier to the next one only if the next one has the higher *real* potential;
2. when oxygen comes to a chain that is wholly loaded, the carriers begin to empty one after the other, and the one next to oxygen is the first.
:::

The word *real* in the first line matters. A carrier can stand a little higher on the table than its neighbour in front, and the chain still runs. The cell moves the rungs by the shares (@eq:nad-real-potential).

::: example ex:rsp-shares (From volts to shares)
A carrier of one electron has $E^{\circ\prime}$ = +0.25 V. How large is its loaded share when its real potential is +0.25 V, and when it is 61.5 mV higher? Take 37 °C.

*Solution.* Turn @eq:nad-real-potential around. For one electron, each step of 61.5 mV is a factor of ten between empty and loaded:
$$ \text{loaded share} = \frac{1}{1 + 10^{(E - E^{\circ\prime})/61.5\,\mathrm{mV}}} . $$ {#eq:rsp-share}
At +0.25 V the exponent is 0, and the share is 1/2. At 61.5 mV more it is 1, and the share is $1/(1 + 10) = 1/11$, or 9 percent.

*Check.* 123 mV give 1/101, about 1 percent. So the share tells the potential well only near $E^{\circ\prime}$. A carrier that is 99 percent loaded could stand anywhere far above.
:::

::: remark rem:rsp-shares-caution (When shares mislead)
The share follows from the real potential *and* from the carrier's own $E^{\circ\prime}$. So the shares need not fall evenly along the chain. If one carrier has an unusually high $E^{\circ\prime}$, it can be fuller than its neighbour in front. And if food comes in slowly, the first carrier can be emptier than the second one. In our own little program (@fig:rsp-oxygen-pulse) this happens as soon as we choke the food. In most tables the shares do fall towards oxygen, and then they give the order quickly. A careful person looks at the pulse as well.
:::

## A pulse of oxygen {#sec:rsp-pulse}

Now to the prediction at the start of the chapter. We have written a small program for it. It has four carriers in a row, each with room for one electron. An electron hops to the next carrier if that one is empty. The speeds are invented. We tried five other sets of speeds. The curves moved, and the order in which the carriers begin to fall stayed the same.

::: figure fig:rsp-oxygen-pulse {fig=b2-10-oxygen-pulse width=1 interactive=oxygen-pulse}
A model. Four carriers are loaded, and at time 0 a little oxygen comes in. Time is counted in mean hops. The grey area shows the oxygen that is left. On the site you choose the time and the amount of oxygen.
:::

Read @fig:rsp-oxygen-pulse from the left.

- The **last haem** falls first. It is the one that touches oxygen.
- Then cytochrome *c* falls, then Q, and NAD last and least. Each one can only give when the next one has room.
- Then for a while nothing changes: a *steady run*. The nearer to oxygen, the emptier is the carrier.
- At about 9 the oxygen is used up. Now the carriers fill again. And who is full first? Again the last haem! It can no longer give, and its neighbours still push.

Did you guess this second half? Many think of a tube that is filled from the front. But a chain of carriers is not a tube. When the end is closed, the electrons pile up at the end, as cars do before a red light.

In the 1940s and 1950s Britton Chance made instruments that could follow such changes in a fraction of a second. He mixed two streams of liquid and looked at the light behind the mixing place [@wikipediachance2026]. With a tool like this one can watch a pulse of oxygen run through a chain. We have not opened his first papers, and the notes say so.

::: check chk:rsp-order
@fig:rsp-check-order has three carriers, K, L and M, after a little oxygen has come in at time 0. The curves are a model.

1. Which carrier stands next to oxygen, and which one next to the food?
2. At what time is the oxygen used up?
3. Which carrier would you expect at the highest real potential during the steady run?
:::

::: figure fig:rsp-check-order {fig=b2-10-check-order width=1}
For @chk:rsp-order. The loaded shares of three carriers.
:::

## What these ways do not show {#sec:rsp-not-shown}

They give an order in *time* and in *volts*. They do not say which carriers sit in the same machine. For this people had to take the wall apart, piece by piece, and in our days look at the pieces with X-rays and with electrons. They do not say how a machine lifts H⁺. And they are blind for carriers without a colour of their own.

They also show nothing about *why* the wall matters. For many years people knew the whole row of carriers and did not know what the fall was used for. That is the next chapter.
