---
title: Distillation
---

::: figure fig:dst-opening-tower {fig=t2-09-opening-tower width=1}
On the left towers of a real plant, with ladders, platforms and round doors. On the right our own drawing of one tower with fifteen doors, and a person beside it. Its sizes are round numbers and no plan of a real plant.
:::

A steel tower stands beside a road. It is as high as a house with eight floors and so narrow that two people could reach round it. A ladder goes up on the outside. And there are fifteen round doors, one above the other, each closed with a ring of bolts (@fig:dst-opening-tower).

When the tower is cold, empty and full of fresh air, a trained person can crawl through such a door. But why should anybody want to get in at fifteen different heights? What is behind each door?

Something is there that must be looked at, cleaned and sometimes changed. And it is there again and again, all the way up.

::: figure fig:dst-three-views-tray {fig=t2-09-three-views-tray width=1}
The same thing in three views: a floor in the tower, one bubble in the liquid with its molecules, and one corner on a diagram.
:::

Behind each door lies a floor with holes. Liquid runs across it, and vapour bubbles up through the holes (@fig:dst-three-views-tray). You know this floor from Chapter 8. There it was a box on paper, and we called it a stage. Now it gets a feed, a fire below and a cold top, and it gets a price.

::: figure fig:dst-look-here-first {fig=t2-09-look-here-first width=1}
Look here first. Three streams cross the border of the tower: the feed, the top product and the bottom product. Two more run in circles, one at the top and one at the bottom.
:::

This chapter designs such a tower with a pencil and a ruler (@fig:dst-look-here-first). At the end you do it by yourself, on one page.

## Goals

After this chapter you can:

- name the parts of a column, and say where it is hot and where it is cold;
- draw both operating lines for a feed, and count the steps;
- find the least number of stages and the least reflux;
- compute the heat for each mole of feed and the width of the tower;
- turn stages into trays;
- say where boiling must stop, and name three ways round this place.

## Are you ready?

1. Liquid and vapour leave a stage in agreement, and $\alpha = 2.5$. The liquid has $x = 0.50$. What is $y$?
2. A column sends two moles back for each mole that leaves at the top. How many moles of vapour come up?
3. How often must you multiply by 2.5 to get from 1 to about 100?

The answers are 0.714, three moles, and five times, because $\ln 100/\ln 2.5 = 5.03$. If two of the three came at once, go on. If not, read the boxes.

> **The curve.** On a stage the ratio of A to B is $\alpha$ times larger in the vapour than in the liquid. This gives $y = \alpha x/(1 + (\alpha - 1)x)$ (@eq:eqs-curve).

> **The line.** Between two floors the balance of the upper part gives $y = \frac{R}{R+1}x + \frac{x_\mathrm{D}}{R+1}$ (@thm:eqs-operating-line). Here $R$ is the reflux ratio (@def:eqs-reflux-ratio). It is *not* the gas constant.

> **Heat of boiling.** To turn a mole of liquid into vapour costs heat, and the vapour gives it back when it becomes liquid again (@def:enf-latent-heat).

## Predict

A column gives a product of 95 percent. Now somebody wants 99.9 percent from the same feed, and the other end as clean as this one. What has to happen to the tower?

- It must be 5 percent higher.
- It must be about twice as high.
- It must be about fifty times as high.

Write down one answer, and one sentence why. The solution is in @sec:dst-nines.

This chapter works with benzene and toluene on paper. Benzene burns and can cause cancer. And distillation is not a thing for a kitchen: a flame or a hot plate under a liquid that burns, in glass that is closed by mistake, is how houses burn. So there is no home lab here. How a laboratory does it, with a teacher, is a subject of Volume F2 (@sec:dis-never-closed).
