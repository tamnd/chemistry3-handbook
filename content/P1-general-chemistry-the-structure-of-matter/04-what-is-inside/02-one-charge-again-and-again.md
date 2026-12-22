---
title: One charge, again and again
---

A drop of oil hangs in the air of a small dark box. It is so small that you see it only as a bright point in a telescope. Robert Millikan in Chicago held one such drop for hours, and let it rise and fall again and again with a stopwatch in his hand. From time to time the drop caught a charge out of the air, and he saw it at once, because the drop changed its speed.

@fig:nuc-oil-drop-setup shows the box. An atomizer, like the one on a bottle of perfume, blows a fog of oil into the upper room. The friction in the spray gives most of the drops a charge. Now and then a drop falls through a small hole into the space between two round brass plates. They are 22 cm wide and 16 mm apart, and a battery gives them up to ten thousand volts.

::: figure fig:nuc-oil-drop-setup {fig=p1-04-oil-drop-setup width=0.85}
The box of Millikan in section, after the description in [@millikan1917, pp. 65 and 66]. The drops are drawn far too large. Their radius was about one thousandth of a millimetre.
:::

## Float a drop {#sec:nuc-float-a-drop}

Two forces matter for a drop that hangs still. Its weight pulls it down, and the plates push its charge up. In @fig:nuc-drop-forces they are equally long in the middle picture. How many charges does this take?

::: figure fig:nuc-drop-forces {fig=p1-04-drop-forces width=0.85}
Three states of one drop with a negative charge. The push of the air always points against the motion. The small push that the drop gets because it floats in air like a ship in water is left out.
:::

::: example ex:nuc-drop (Three charges hold a drop of oil)
A drop of oil has the radius $r = \qty{1.0e-6}{m}$, and the oil has the density $\rho = \qty{920}{kg/m^3}$. The drop carries three elementary charges, and we take their size from today's tables. What voltage holds it?

*The weight.* The mass is the density times the volume of a ball,
$$ m = \frac{4}{3}\pi r^3\rho = \qty{3.85e-15}{kg}, $$
so the weight is $m g_\mathrm{n} = m \times \const{g_n} = \qty{3.78e-14}{N}$.

*The field.* The push $Q\mathcal{E}$ must be as large as the weight, and $Q$ is three elementary charges. So
$$ \mathcal{E} = \frac{m \times \const{g_n}}{3 \times \const{e}} = \qty{7.86e4}{V/m}. $$
The plates are $d = \qty{0.016}{m}$ apart, so the voltage is $\mathcal{E}d = \qty{1260}{V}$. A torch battery has 1.5 V, so 840 of them in a row would give it. Such a row can kill, and so this is a sum on paper.
:::

So a handful of charges is enough to carry a drop. That is why the method works. One charge more or less changes the push by a third here, and you can see that with your eyes.

## Count with a stopwatch {#sec:nuc-count-with-a-stopwatch}

You could now measure the radius of each drop and compute its charge. But the most important result needs neither the radius nor the density. It needs one drop and a watch.

Let the drop fall with the plates off. The air holds it back, and after an instant it falls with a steady speed $v_1$. In still air the push of the air grows in proportion to the speed. Now turn the plates on, so that the drop rises with the steady speed $v_2$. The force $Q\mathcal{E}$ must then hold the weight and also the push of the air against the rise. Compare the two states, and the unknown push of the air cancels:
$$ \frac{Q\mathcal{E}}{m g_\mathrm{n}} = \frac{v_1 + v_2}{v_1}. $$ {#eq:nuc-drop-speeds}

The weight, the field and $v_1$ stay the same as long as you keep the same drop and the same voltage. So the charge is in proportion to the sum $v_1 + v_2$. A speed is a distance divided by a time, and the distance was always the same, 10.21 mm. So you can also add $1/t_1$ and $1/t_2$.

Try it with drop number 14 of Millikan's paper [@millikan1913, Table VI]. It fell in 18.73 s each time. The first rise took 46.17 s, and the sum is $1/18.73 + 1/46.17 = 0.0750$ for each second. Then the drop caught something. The next rise took only 17.90 s, and the sum was 0.1093. The two sums are as 11 to 16. After more changes the sums were as 11, 10, 16, 17, 8, 14, 10, 9 and 8. No sum was as 11.4 or as 9.7, as you can see in @fig:nuc-charge-in-steps.

::: figure fig:nuc-charge-in-steps {fig=p1-04-charge-in-steps width=1}
Drop 14 at eighteen rises. The height of a dot is $1/t_1 + 1/t_2$, divided by 0.006844 for each second, which is the unit in the table of [@millikan1913]. The times at some dots are the times of the rise. A drop with little charge rises slowly: 730 s is more than twelve minutes for one centimetre.
:::

A charge that flows like water could have any size. The charge of this drop goes up and down a staircase, and it never stands between two stairs.

## Find the unit yourself {#sec:nuc-find-the-unit-yourself}

Another drop was watched for about four hours, and it had thirteen different charges [@millikan1917, p. 74]. In the units of that experiment the small ones were 19.66, 24.60, 29.62, 34.47, 39.38, 44.42 and 49.41. The large ones were 53.91, 59.12, 63.68, 68.65, 78.34 and 83.22. Is there one number that fits into all of them a whole number of times?

Look at the differences first. From 19.66 to 24.60 there are 4.94, then 5.02, then 4.85. So the unit may be near 5. Now lay the charges on a comb whose teeth are one unit apart, as in @fig:nuc-charges-on-a-comb. With a bad unit some charges hit a tooth by chance, and others miss. With the right unit all thirteen sit on teeth.

::: figure fig:nuc-charges-on-a-comb {fig=p1-04-charges-on-a-comb width=1}
The same thirteen charges on three combs. A filled dot is near a tooth, less than 0.18 of the distance between two teeth. An open dot is farther away. On the comb with 4.917, the unit of [@millikan1917], the drop had every number of charges from 4 to 17 except 15.
:::

How good is a unit? Measure for each charge how far it is from the nearest tooth, as a part of the unit, and take the root of the mean square. We call this number the [misfit]{.idx}. Charges that lie anywhere give about 0.29. In @fig:nuc-find-the-unit you see the misfit for every unit from 2 to 12.

::: figure fig:nuc-find-the-unit {fig=p1-04-find-the-unit width=0.85 interactive=find-the-unit}
The misfit of the thirteen charges. The lowest point is at 4.91. The second hole is at half of this, 2.45.
:::

The second hole is not an error. A comb with half the distance has all the old teeth and new ones between them, so every charge still sits near a tooth. A third of the unit would do it too. And when the teeth stand as close together as the errors of the charges are large, each number is near some tooth, and the test says nothing. So you take the largest unit that fits. This is also the limit of the method. If every charge in nature came in pairs, a drop could show you only the pair, and you would not know it.

Yet Millikan did this for thousands of drops, of oil, of glycerin and of mercury. In every drop the charge from the friction in the spray was a whole number of the smallest charge that a drop ever caught from the air [@millikan1917, p. 71]. No half of it turned up.

## The size of the charge {#sec:nuc-size-of-the-charge}

To turn the unit into coulombs you do need the size of the drop, and Millikan got it from the speed of the fall. His result of 1913 is, in the units of today, $1.592\times10^{-19}$ C, and he gave it a limit of 0.2 percent [@millikan1913]. The value today is $\const[4]{e}$. It is 0.6 percent larger than his, so his limit was too narrow. In the same paper he warned that how strongly air holds back a drop was the least certain number in the whole method. This charge is called the [elementary charge]{.idx}, with the letter $e$.

Now go back to the question that the bent ray left open. The electron has 1836 times as much charge for each kilogram as the hydrogen ion. Has it more charge, or less mass? One mole of hydrogen ions carries 96,485 C. Divide by the number of ions in a mole, and you get
$$ \frac{\const{F}}{\const{N_A}} = \const[4]{e} $$
for one ion. This is one step of the staircase. The electron has a step of the same size with a minus sign, so its charge is not large at all. Its mass is small:
$$ m_\mathrm{e} = \frac{\const{e}}{\qty{1.759e11}{C/kg}} = \const[4]{m_e}. $$ {#eq:nuc-electron-mass}

A hydrogen atom is about 1837 times as heavy. So the electrons are nearly nothing in the mass of an atom, and they carry all of its negative charge. That makes the old question sharper: what carries the rest?

What had to go this time? The idea that charge is a smooth fluid that you can pour out in any amount. It comes in pieces, and all pieces have one size.

::: check chk:one-charge-again-and-again
1. A drop hangs still. You raise the voltage a little. What happens, and why does the drop soon move with a steady speed?
2. A drop has 5 charges and hangs still at 1200 V. It loses one charge. Which voltage holds it now?
3. Four drops have the charges 6.4, 9.6, 16.0 and 22.4, all in $10^{-19}$ C. Which is the largest unit that fits? How do you know that the true unit may be smaller?
4. Why does Millikan not need the radius of drop 14 to show that charge comes in steps?
:::
