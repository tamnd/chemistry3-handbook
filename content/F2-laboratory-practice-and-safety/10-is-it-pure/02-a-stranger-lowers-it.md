---
title: A stranger lowers it
---

Go back to the edge of the crystal, where two traffics meet: molecules that leave, and molecules that come back. Now let one in five molecules of the melt be a stranger, and look again. @fig:mel-stranger has both cases side by side. What has changed?

::: figure fig:mel-stranger {fig=f2-10-stranger-in-the-melt width=1}
The edge of a crystal under its melt. The thickness of an arrow stands for the number of molecules that pass in a second. (a) All molecules of the melt are of the kind that builds the crystal. (b) One in five is a stranger.
:::

In the crystal, nothing. It is made of the same molecules in the same seats, and they leave as often as before. That is the red arrow of the figure, and it is equal on both sides. But of five molecules that come down from the melt, one is of the wrong shape. It finds no seat that fits and turns round. So the traffic back to the crystal is only four fifths of what it was.

The two are no longer equal. More molecules leave than come back, and the crystal shrinks, at a temperature at which it was at rest before. To stop this you have to cool the tube. In the cold fewer molecules leave, and at some lower temperature the two traffics are equal again. This is the new melting temperature. Chemists speak of a **lowering of the melting temperature** (in older books, a depression of the melting point).

The stranger does not attack the crystal, and it does not have to be warm, acid or strong. It is in the way. It takes a part of the places in the melt, and this is all it does.

## The melt has more ways to be {#sec:mel-more-ways}

The same thing can be said by counting. A crystal of one kind of molecule can be built in one way: each seat gets the same molecule. For a melt with a few strangers there are many ways, because the strangers can stand here or there. @fig:mel-more-ways counts them for ten places.

::: figure fig:mel-more-ways {fig=f2-10-more-ways-in-the-melt width=0.8}
Ten places, and zero to four strangers on them. The bars show in how many ways the strangers can stand. Under each bar is one of these ways.
:::

One stranger has ten ways and two have 45. A real drop has far more places than ten, and its numbers cannot be printed in any book, but the direction is the same. Something that can be in more ways is found more often. @sec:why-log-of-ways in volume P2 makes a quantity of this, the entropy, and shows how it is weighed against the heat of melting. Here it is enough to say that strangers give the liquid an advantage over the crystal, and so the liquid wins at a temperature at which it had no chance before.

## How far does it fall? {#sec:mel-how-far}

For a few strangers the answer is a straight line.

::: law law:mel-lowering (Strangers lower the melting temperature) {lean="none: a law for ideal melts, its derivation is in volume P2 and a short one is a problem of this chapter"}
A solid melts at the temperature $T_0$ when it is pure, and its melting takes the heat $\Delta H$ for one mole. When its melt holds a small amount fraction $x$ of strangers, the last crystal disappears at a temperature that is lower by
$$ T_0 - T = \frac{R\,T_0^2}{\Delta H}\, x. $$ {#eq:mel-lowering}
This holds when the strangers mix with the melt and do not go into the crystal.
:::

Here $R$ is the gas constant, and $T_0$ has to be in kelvin. Notice what is not in the formula: the name of the stranger. It does not matter how heavy it is, how strong or how large. Only the number of its molecules counts. The fraction in front of $x$ belongs to the solid that melts. A solid that needs little heat for its melting falls far, and one that needs much heat falls little.

::: example ex:mel-benzoic (Two in a hundred)
Benzoic acid has $T_0 = \qty{395.5}{K}$ and $\Delta H = \qty{18.0}{kJ/mol}$ [@linstrom2026]. How far does the end of its melting fall for each percent of strangers?

The factor is
$$ \frac{R\,T_0^2}{\Delta H} = \frac{\const[4]{R} \times (\qty{395.5}{K})^2}{\qty{18000}{J/mol}} = \qty{72.3}{K}. $$
One percent is $x = 0.01$, and it takes away 0.72 K. Two percent take away 1.4 K, five 3.6 K, and ten percent 7.2 K.

The line is only good for small numbers. The full law, which has a logarithm in place of $x$, gives 0.7, 1.5, 3.7 and 7.5 K. The last crystal then goes at 121.6, 120.9, 118.7 and 114.9 °C. You find both in @fig:mel-fall. Up to about five percent the difference is smaller than what you can read in a tube.
:::

::: figure fig:mel-fall {fig=f2-10-fall-with-strangers width=0.8}
The end of the melting of benzoic acid. The line in full is the law with the logarithm, the dashed line is @eq:mel-lowering.
:::

There is the answer to the question of the opening. With two strangers in a hundred, the last crystal goes at 121 °C. Most people guess more. One and a half degrees does not look like much for a solid in which every fiftieth molecule is wrong, and it tells you how careful you have to be with the thermometer.

You can also read the law from right to left.

::: example ex:mel-how-pure (How pure is it?)
A sample of benzoic acid is clear at 120.9 °C and not at 122.4 °C. How much of it is not benzoic acid?

The fall is 1.5 K, and each percent costs 0.72 K, so the melt holds 1.5/0.72 = 2.1 percent of strangers. That is 2 molecules in 100. You do not know what they are, and you do not know their mass. If they are light, their share of the mass is smaller than 2 percent, and if they are heavy, it is larger.

*Where is the doubt?* The law sees only strangers that mix with the melt and stay out of the crystal. Others may hide in the sample. So the answer is "at least two percent".
:::

## What does not count, and what counts double {#sec:mel-what-counts}

Three kinds of dirt escape the law. Sand is one: it does not dissolve in the melt, its grains lie at the bottom of the tube, and the crystals beside them melt as if nobody were there. Only the drop never gets clear. The second kind is a stranger that fits into the crystal. A molecule of nearly the same shape can take a seat, and then it is missing in the melt, and it may even raise the melting temperature. The Japanese pharmacopoeia measures the purity of medicines from their melting, and it names both cases as limits of the method. It also asks for less than about 2 percent of strangers [@jp2016, pp. 70 and 71]. The third kind is gone before the end, because it boils off while the tube gets warm.

Another kind counts more than you would think.

::: example ex:mel-water-counts (Only a little wet)
Somebody is in a hurry and tests 2.00 g of benzoic acid that still holds 0.03 g of water, 1.5 percent of the mass. What amount fraction is this?

Benzoic acid has 122.1 g/mol, so there are 2.00/122.1 = 0.0164 mol of it. Water has 18.0 g/mol, and 0.03 g of it are 0.0017 mol. Of all the molecules,
$$ x = \frac{\qty{0.0017}{}}{\qty{0.0164}{} + \qty{0.0017}{}} = \qty{0.09}{} $$
are water. By mass they are 1.5 percent, by number 9 percent, because a molecule of water is so light (@fig:mel-water-light). If all of this water stayed in the melt, the end of the melting would fall by more than 6 degrees. In an open tube a part of it escapes, and nobody knows how much, so the number that comes out says nothing about the solid. That is why the powder is dried before it is melted.
:::

::: figure fig:mel-water-light {fig=f2-10-water-is-light width=0.8}
The same wet sample, counted in two ways. The law asks for the second bar, the count of molecules.
:::

Water is itself a solid that melts, and so it obeys the law like any other. Salt on a road is the best known case. @fig:mel-road shows a road at −3 °C.

::: figure fig:mel-road {fig=f2-10-salt-on-ice-cousin width=1}
A road at −3 °C. The salt makes a little salt water with the ice, and in contact with salt water ice melts below 0 °C. The layers are drawn much too thick.
:::

Ice needs 6.01 kJ/mol to melt at 273.15 K [@feistel2006, table 19], so its factor is 103 K. To keep a road wet at −3 °C the water must hold 3 percent of strangers. A salt has an advantage here: it falls apart into ions, and each ion counts. One unit of sodium chloride brings two strangers. Sugar brings one for each molecule, and its molecule is six times as heavy as a unit of salt, so a gram of salt does the work of almost twelve grams of sugar. You can test this in the lab of this chapter with a cup of ice and a spoon.

## The first drop, and a mix that melts at once {#sec:mel-first-drop}

So far we have watched the last crystal. What about the beginning?

When the first tiny drop appears, almost all of the benzoic acid is still solid. The strangers are not in the crystals. They are all in the drop, close together. In this drop they are not 2 percent. They may be 40 percent, and that is why it can be liquid at 86 °C. As the tube gets warmer, more benzoic acid melts and thins them out, step by step, until at the end the last crystal floats in a melt with 2 percent. @fig:mel-first-and-last follows this for all amounts of strangers up to 10 percent.

::: figure fig:mel-first-and-last {fig=f2-10-first-drop-and-last-crystal width=0.8}
Benzoic acid with a second solid, cinnamic acid, as the stranger. The upper line is the end of the melting. The middle line shows where a fifth of the sample is liquid. The dashed line is the first drop, which nobody sees when there are few strangers. Computed with the full law.
:::

The band between the upper lines is what you call the melting range. It is closed on the left, where the solid is pure, and it opens fast. This is why the width of the range is a finer sign than its end. With 2 percent of strangers the end has moved by only 1.5 K, and the range is already 6 K wide.

Now the picture has a dashed line that does not care how many strangers there are. The first drop of all comes at 86 °C, with one percent or with ten. This is the lowest temperature at which the two solids can be liquid together, and it has a name: the eutectic temperature. @fig:mel-sharp-mixed shows where it comes from. Benzoic acid falls from the left when cinnamic acid is added. Cinnamic acid falls from the right when benzoic acid is added. The two lines have to meet.

::: figure fig:mel-sharp-mixed {fig=f2-10-sharp-can-be-mixed width=0.8}
Benzoic acid and cinnamic acid in all proportions, computed with the simplest law. Above the full lines all is liquid. Below the dashed line all is solid. In between there are crystals in a melt.
:::

And here is a trap. Suppose that the mix has the composition of the meeting point, 42 percent of cinnamic acid. The first drop comes at 86 °C, and the last crystal goes at 86 °C too. The mix melts at once, as sharply as a pure solid. Such a mixture is called [eutectic]{.idx}. So a sharp range is not a proof that a solid is pure. What gives the mix away? A chemist grinds a part of it with a little pure benzoic acid. This powder is off the meeting point, and its range opens upward. A pure solid would do the opposite, since any stranger pulls its end down.

::: check chk:a-stranger-lowers-it
1. Benzoic acid holds 3 percent of a stranger. Where does the last crystal go?
2. The same benzoic acid holds 3 percent of fine glass powder and nothing else. Where does its last crystal go now, and what do you see in the tube?
3. Two solids both melt at 400 K. One needs 15 kJ/mol to melt, the other one 30 kJ/mol. Which of them falls farther with one percent of strangers, and how much farther?
4. A sample with 2 percent of strangers is melted, cooled until it is solid, and melted again. Is the second range better than the first?
:::

The last trick, adding something on purpose, is more than a trick. Until now a stranger was dirt. In the next section it becomes a tool, and the two bottles get their labels back.
