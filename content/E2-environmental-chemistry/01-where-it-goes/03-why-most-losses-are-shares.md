---
title: Why Most Losses Are Shares
---

## The same door for everybody {#sec:wdg-same-door}

A steady state does not come by itself for every kind of loss. Imagine a clerk who takes 10 g out of a store each day, no matter how much is in it. If 11 g come in each day, the store grows for ever. If 9 g come in, it runs empty. Only at exactly 10 would it stay, and nothing would hold it there.

Nature mostly does not work like this clerk. Look at @fig:wdg-same-door. A box holds 100 molecules, and in one minute 10 of them find the door. Another box of the same size holds 50. How many find the door now? Each molecule moves as before. It does not know how many others there are. So each has the same chance as before, one in ten, and 5 leave.

::: figure fig:wdg-same-door {fig=e2-01-the-same-door width=1}
Two boxes with the same door. On the left a tenth of 100 molecules leaves in one minute, on the right a tenth of 50. The number differs, and the share is the same. A drawing.
:::

What leaves is a *share* of the store. You have met this as a reaction of first order in P2 (@sec:fas-first-order), and you may have met it as the medicine that leaves the blood in E1 (@sec:pil-share). The share that leaves in a unit of time is the [[rate-constant>|rate constant]] $k$, and

$$ \text{loss} = k\,m. $$ {#eq:wdg-loss}

Here $k$ was one tenth per minute. How is it joined to the residence time? The residence time is the store divided by the loss, $\tau = m/(km)$, and the store cancels:

$$ \tau = \frac{1}{k}. $$ {#eq:wdg-tau-k}

A tenth leaves in a minute, so a molecule stays for ten minutes. Notice what fell out: $m$. If the loss is a share, the residence time does not depend on how much is in the box. It belongs to the substance and to the box, and not to the amount.

This is why it can stand in a table.

## Where the lines cross {#sec:wdg-crossing}

Draw the loss against the store. If the loss is a share, you get a straight line through zero, and it gets steeper when $k$ is larger. Now draw the source into the same picture. It does not care how full the box is, so it is a level line. The two lines cross once (@fig:wdg-loss-share).

::: figure fig:wdg-loss-share {fig=e2-01-loss-is-a-share width=1}
The loss, a line through zero, and the source, a level line. Where they cross, as much leaves as comes. The shares are those of a gas with a residence time of ten years and a source of 50 units a year. The numbers are invented, and both lines are computed.
:::

What does the box do away from this point?

- *Left of the crossing* the box is too empty. The source lies above the loss, so the store grows and moves to the right.
- *Right of the crossing* the box is too full. The loss lies above the source, so the store falls and moves to the left.

From both sides it goes to the same place, and nobody steers it (@fig:wdg-too-full). That is why the level in the tub finds its height, and why the air has never run dry of water. The store at the crossing is $m_\infty = S\tau$. The small sign $\infty$ means "after a long time".

::: figure fig:wdg-too-full {fig=e2-01-too-full-too-empty width=1}
Three boxes with the same source. Left: too empty, more comes than goes. Middle: as much comes as goes. Right: too full, more goes than comes. The width of an arrow is its flow. A drawing.
:::

::: check chk:wdg-crossing
Use @fig:wdg-check-crossing.

1. The source rises from line 1 to line 2. How far does the crossing move, in units of the store?
2. The source stays at line 1, but the substance now leaves twice as fast. Draw the new line of the loss. Where does it cross?
3. Which of the two changes alters the residence time?
:::

::: figure fig:wdg-check-crossing {fig=e2-01-check-crossing width=1}
For @chk:wdg-crossing. The line through zero is the loss. The two level lines are two sources. The numbers are invented.
:::

## When the loss is not a share {#sec:wdg-not-a-share}

The rule has limits, and they matter.

*The door gets crowded.* A sink can have only so many places. Think of the enzymes of P2, or of a drain that is as full as it can be. Then more substance does not make the loss larger, and the loss is the work of the clerk after all. A river that gets too much waste shows it. The small living things in it need oxygen, and when the oxygen is used up, the loss gets slower and not faster. Chapter 8 is about this.

*The substance uses up its own sink.* Methane leaves the air because it meets the [[radical>]] OH, a water molecule that has lost one hydrogen atom and reacts with nearly everything. (Chapter 3 has its story.) Each molecule of methane that reacts takes one OH with it. More methane leaves less OH for the rest, and then each molecule of methane lives a little longer. So for methane $k$ is not constant. An extra tonne of methane fades with about 12 years and not with 9 [@saunois2025]. In this chapter we leave this out, and we tell you so. E5 has the reason.

*Something changes the door.* A year with much rain washes the air faster. A cold year takes less water out of the sea. The box model takes a mean over all this.

In most cases of this volume, "a share leaves" is a good first answer. Make it your first question too: does a molecule in this box have the same chance to leave if there are twice as many of them?
