---
title: Convection and Dimensionless Numbers
---

::: figure fig:cnv-opening-two-pots {fig=t2-05-opening-two-pots width=1}
The same soup, the same shape, ten times the length. The small pot has 1 L and the large one 1000 L. The person has the same scale as the large pot.
:::

A cook has a soup that never burns. The pot holds one litre, and a spoon goes round in it now and then. One day the cook needs a thousand litres. The new pot has the same shape. It is ten times as wide and ten times as high. The flame below it is a thousand times as strong, so that each litre gets as much heat as before. And the soup burns.

What did *not* grow with the pot? Compare the two pots line by line.

| What | Small pot | Large pot | How many times |
| --- | ---: | ---: | ---: |
| width and height | 10.8 cm | 108 cm | 10 |
| bottom | 92 cm² | 0.92 m² | 100 |
| wall with the bottom | 461 cm² | 4.61 m² | 100 |
| soup | 1.0 L | 1000 L | 1000 |
| bottom for each litre | 92 cm² | 9.2 cm² | a tenth |
| heat through each cm² of the bottom | 6 W | 60 W | 10 |
| time for heat to reach the middle through soup that rests | 3 h | 12 days | 100 |

The soup grew a thousand times and the bottom only a hundred times. So ten times as much heat must pass each square centimetre. The middle of the pot is ten times as far away. The recipe is the same, and the pot is another machine.

::: figure fig:cnv-three-views-wall {fig=t2-05-three-views-wall width=1}
Water flows past a warm wall, in three views. On the left what you see, in the middle what the fluid does near the wall, on the right the temperature. The eddies are drawn by hand, and the curve is computed.
:::

In Chapter 3 heat crossed layers that stood still, and you knew the thickness of each layer. Here the water moves. It carries heat away in eddies, and nobody can say where each eddy goes. But one thing helps. Close to the wall the water is nearly at rest, and this thin layer holds back most of the heat (@fig:cnv-three-views-wall). If you know how thick it is, you know the flux.

::: figure fig:cnv-look-here-first {fig=t2-05-look-here-first width=1}
Look here first. A wall, a thin still layer, and beyond it water that has the same temperature everywhere. All the difference lies across the thin layer.
:::

This chapter has two steps. First the layer gets a name, and you measure it without seeing it (@fig:cnv-look-here-first). Then you find out why a few pure numbers, with no unit at all, tell the thickness of the layer for water, air and syrup, in a thin tube and in a wide pipe.

## Goals

After this chapter you can:

- say what a heat transfer coefficient hides, and turn it into a film and back;
- tell whether a flow in a pipe is smooth or turbulent;
- build the pure numbers of this chapter as ratios, and say each of them in one sentence;
- read a coefficient from a measured curve, and say how far it can be wrong;
- foretell heat from friction, and evaporation from heat;
- say what cannot stay the same when a tank grows.

## Are you ready?

1. A layer of still water is 1.0 mm thick, and its two sides differ by 10 °C. The conductivity of water is 0.60 W/(m K). How much heat crosses one square metre in a second?
2. On an axis that goes in powers of ten, where is the number 30: in the middle between 10 and 100, or a little to one side?
3. The left side of an equation is a speed. On the right stands $x^2/D$, with $x$ in m and $D$ in m²/s. Can the equation be right?

The answers are these. In question 1 it is $0.60\times10/0.0010$ = 6000 W/m². In question 2 it is close to the middle, since the root of 1000 is 32. In question 3 it cannot, because the right side is a time. If two of the three came at once, go on. If not, read the boxes.

> **A layer is a resistance.** A flux is a difference divided by a resistance. For heat through a layer of the thickness $\delta$ the resistance of one square metre is $\delta/\lambda$. Layers in a row add their resistances, and the largest one decides. Chapter 3 has this for walls and windows, and Chapter 4 has it for vapour in still air.

> **Units check an equation.** Both sides of an equation have the same dimension (@law:uni-same-dimension). You can use this to find a formula, too: a time from a length and a diffusion coefficient can only be $x^2/D$ with a pure number in front (@sec:uni-time-from-a-unit).

## Where this chapter stands

This is the last chapter of the first part. The first four had one slice, three fluxes and still layers. Here all three fluxes meet a fluid that moves. The coefficients of this chapter go into every machine that follows: the friction into pipes and pumps (Chapter 6), $h$ into heat exchangers (Chapter 7), and $k$ into towers and membranes (Chapters 10 and 12).

## Predict

A tank of 1 L with a stirrer is mixed after a few seconds. Now take a tank of the same shape with ten times the length. Its stirrer gets the same power *for each litre*. How long does the mixing take now?

- the same time
- twice as long
- about five times as long
- a hundred times as long

Write down one answer and one reason. @sec:cnv-what-stays has the solution, and by then you can compute it.
