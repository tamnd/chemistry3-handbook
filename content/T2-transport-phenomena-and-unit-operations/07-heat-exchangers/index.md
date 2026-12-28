---
title: Heat Exchangers
---

::: figure fig:hxr-opening-milk-plates {fig=t2-07-opening-milk-plates width=1}
A stack of thin steel plates in a dairy, cut open. Hot milk runs down in every second gap. Cold milk runs up in the gaps between. The two never touch, and their temperatures change places.
:::

Cold milk with 4 °C comes into a dairy. It must be 74 °C hot for some seconds, and then it must be cold again. To warm one kilogram by 70 degrees takes 273 kJ. A dairy that treats one kilogram in each second would need a heater of 273 kW, and after it a cooler of the same size. But this dairy pays for 27 kW (@fig:hxr-opening-milk-plates). Who gives the rest?

The milk does. The milk that was hot a moment ago flows on one side of a thin plate. On the other side comes the milk that is still cold. The first must be cooled, and the second must be warmed. In a good plant 94 or 95 % of the heat goes back in this way [@tetrapakheat2026].

This is stranger than it sounds. Mix equal amounts of cold and hot milk, and you get the middle, 39 °C. Here the cold milk leaves with 67 °C, and it has never touched anything hotter than 74 °C. In this chapter you find out how a stream gets past the middle, how large the plates must be for it, and what stops you from getting back the last tenth.

::: figure fig:hxr-three-views-exchanger {fig=t2-07-three-views-exchanger width=1}
The exchanger in three views: what you see, what happens at one plate, and how the two temperatures run along the way.
:::

Chapter 3 had one wall with fixed temperatures on its two sides. Here both sides flow (@fig:hxr-three-views-exchanger). So the temperatures change along the wall, and so does the step between them. This step drives the heat. The whole chapter is about keeping it alive.

::: figure fig:hxr-look-here-first {fig=t2-07-look-here-first width=1}
Look here first. One wall, one hot stream, one cold stream. They run in opposite directions, and at each place the hot one is a little hotter.
:::

## Goals

After this chapter you can:

- draw both temperatures along the wall, for two streams that run together and for two that run against each other;
- add up the resistances of a wall between two fluids, and say which one is worth your money;
- find the area of an exchanger from four temperatures, and the temperatures at the exit from an area;
- say what a tenth of a millimetre of dirt costs, and choose a day for cleaning;
- find the least heat that a plant with many streams must buy, before anybody draws an exchanger.

## Are you ready?

1. A stream of 2 kg/s of water cools from 80 to 50 °C. How much heat does it give in each second?
2. Three layers in a row have the resistances 0.2, 0.1 and 0.7 m² K/kW. Which share of the fall does the third one take?
3. Which number has the logarithm 2.30, if the base is e?

The answers are these. In question 1 it is $2\times4.18\times30 = 251$ kW (@eq:enf-sensible). In question 2 it is 70 % (@thm:cdc-series). In question 3 it is 10 (@sec:are-log). If two of the three came at once, go on. If not, read the boxes.

> **The heat of a stream.** A stream with the mass flow $\dot m$ that warms by $\Delta T$ takes the heat $\dot Q = \dot m c_p\Delta T$ in each second. We write $C = \dot mc_p$ and call it the *heat flow of one degree*, in kW/K. A stream with 4 kW/K takes 4 kW for each degree.

> **Resistances in a row.** A layer has the resistance $d/\lambda$, and the resistances of layers in a row add. The largest one takes the largest part of the fall (@sec:cdc-series).

> **A film.** Next to a wall each fluid has a thin layer that hardly moves. It holds heat back like a layer of a solid. Its resistance is $1/h$. For water that flows fast through a pipe $h$ is some thousand W/(m² K), and for air it is 10 to 100 [@wikipediaheattransfercoefficient2026]. Chapter 5 is about this number. Here we take it as given.

## Where this chapter stands

Chapter 1 gave the idea that a flux needs a slope, and Chapter 3 gave the row of resistances. Volume T1 has the account of an exchanger: what one stream gives, the other one takes (@sec:enf-exchanger). It says how much heat goes over when you know the temperatures. It does not say how large the wall must be. That is our part.

The idea of two streams that run against each other is larger than heat. Chapter 8 washes a cloth in this way (@sec:eqs-shirts). The columns and the membranes of the later chapters do it too.

## Predict

You have hot water of 60 °C and cold water of 20 °C, in equal amounts. They run past each other through an exchanger, with a wall between them. You may make it as long as you like. What is the highest temperature that the cold water can reach?

- 40 °C
- 50 °C
- nearly 60 °C
- more than 60 °C

Write down one answer and one reason. The solution is in @sec:hxr-against.
