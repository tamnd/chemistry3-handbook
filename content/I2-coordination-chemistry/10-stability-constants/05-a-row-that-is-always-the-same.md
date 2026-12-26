---
title: A Row That Is Always the Same
---

So far we stayed with one metal and changed the ligand's number. Now keep the ligand and change the metal. In this section all constants are for an ionic strength of 0 and 25 °C, if nothing else is said, and all come from one table [@phreeqcminteq2024].

## One ligand and six metals {#sec:stb-six-metals}

Manganese, iron, cobalt, nickel, copper, zinc. They stand side by side in the periodic table, and all of them make an ion with charge 2+.

::: example ex:stb-row (The first en on six metals)
*The question.* How does the constant of $\ce{M^2+ + en <=> [M(en)]^2+}$ change along the row?

| Metal ion | Mn | Fe | Co | Ni | Cu | Zn |
| --- | --- | --- | --- | --- | --- | --- |
| $\log K_1$ | 2.74 | 4.26 | 5.5 | 7.32 | 10.5 | 5.66 |

*Step by step.* From manganese to copper each metal holds en better than the one before: by 1.5, 1.2, 1.8 and 3.2 powers of ten. Then comes zinc, and the constant falls by 4.8.

*Both ends.* From manganese to copper it is $10.5 - 2.74 = 7.8$ powers of ten, a factor of sixty million. The two metals are only four places apart.

*Test with the second table.* Bjerrum has 2.73, 4.28, 5.89, 7.66 and 5.92 for all but copper, in salt water [@bjerrum1945]. Other numbers, and the same order.
:::

::: figure fig:stb-row {fig=i2-10-row-from-mn-to-zn width=1}
The first constant of six metal ions with en and with EDTA. EDTA can hold a metal with six atoms at once, so its curve lies much higher. (Why that is so is the question of the next chapter.)
:::

Is this about en? Take other ligands. Glycine holds with a nitrogen and an oxygen atom. Citrate, from lemons, holds with oxygen atoms only. Salicylate, a close relative of aspirin, holds with two oxygen atoms.

::: figure fig:stb-many {fig=i2-10-row-with-many-ligands width=1}
The same six metals with seven ligands. Five curves climb to copper and fall to zinc. Acetate and sulfate lie nearly flat. Iron with glutamate is missing in the table.
:::

They climb, all of the strong ones, and the top is copper every time. The steepness is different and the order is the same. In 1948 Harry Irving and Robert Williams wrote a short note about this order in *Nature*, and in 1953 a long paper [@irving1948; @irving1953]. (We have read neither of them, only their titles.)

::: law law:stb-irving-williams (The row of Irving and Williams) {lean="none: an order found by measuring, with exceptions"}
For ions with charge 2+ and one and the same ligand, the constants usually stand in the order

$$\ce{Mn} < \ce{Fe} < \ce{Co} < \ce{Ni} < \ce{Cu} > \ce{Zn}$$

This is the **Irving-Williams series**. It is for ions with room for six neighbours and with as many single electrons as they can have [@wikipediastability2026].
:::

"Usually" again. In our table one ligand breaks the order: tartrate, with 3.38, 3.10, 3.05, 3.46, 3.97 and 3.43. Manganese stands too high there. The steps are a few tenths, and as you know from the last chapter two good tables can differ by as much. A second table would have to decide whether this is a fact about tartrate or about the table. And with acetate and sulfate there is hardly any order to see: 1.4, 1.4, 1.38, 1.37, 2.21 and 1.58 for acetate. *A weak ligand makes a flat row.* The rule helps where the constants are large.

## Smaller, and then a hump {#sec:stb-humps}

Where does the climb come from? Two reasons can be told apart with a ruler.

*The size.* From manganese to zinc five more protons sit in the nucleus. The cloud is pulled in, and the ion becomes smaller. A lone pair comes closer to a smaller ion with the same charge. This would give a slow climb over the whole row, and zinc would have to stand at the top.

It does not. So draw the line from manganese to zinc, and look at what stands above it.

::: figure fig:stb-humps {fig=i2-10-size-line-and-humps width=1}
Three en together, $\log\beta_3$, from Bjerrum's table. The line from manganese to zinc stands for the size. The arrows show how far iron, cobalt and nickel lie above it. Zinc was measured at 25 °C and the others at 30 °C [@bjerrum1945].
:::

*The shelves.* Iron lies 2.4 powers of ten above the line, cobalt 5.2 and nickel 8.6. That is about 1 to 2 to 3, with nickel a bit too high. Do you know a count that goes like this?

| | Mn | Fe | Co | Ni | Zn |
| --- | --- | --- | --- | --- | --- |
| d electrons | 5 | 6 | 7 | 8 | 10 |
| on the lower shelf | 3 | 4 | 5 | 6 | 6 |
| on the upper shelf | 2 | 2 | 2 | 2 | 4 |
| energy in gaps | 0 | −0.4 | −0.8 | −1.2 | 0 |

(Count it yourself with −0.4 for each electron below and +0.6 for each one above, @sec:cfs-add-electrons.) With water round the metal there is a gap, and with en there is a larger one. So an ion wins 0.4, 0.8 or 1.2 times the *difference* of the two gaps when en takes the place of water. For manganese and zinc the sum is 0, whatever the gap is. They are the right two points for the line.

::: remark rem:stb-humps-in-energy (Does the size of the hump fit too?)
For nickel the gap grows from $\qty{8500}{cm^-1}$ with water to 11,200 with en (@sec:cfs-four-colours). That is $\qty{2700}{cm^-1}$, or 32.3 kJ/mol. We use the same difference for iron and cobalt, for want of better.

| | from the constants | from the shelves |
| --- | --- | --- |
| iron | 14 kJ/mol | 13 kJ/mol |
| cobalt | 30 kJ/mol | 26 kJ/mol |
| nickel | 50 kJ/mol | 39 kJ/mol |

The order of size is right, and the numbers from the shelves are too small, more so to the right. Nothing was fitted here. Do not make too much of it either: the straight line is our own invention, and nobody has measured how the size would act by itself.
:::

## Copper does not play fair {#sec:stb-copper-high}

From the shelves copper should win less than nickel, 0.6 gaps and not 1.2. It stands highest in every row.

Look at the next en. For the second one the table has 9.1 for copper and 6.18 for nickel. For the third it has 4.1 for nickel, and for copper nothing at all. Bjerrum saw the same with ammonia: four are held well, the fifth hardly, and a sixth he did not find, not even in liquid ammonia [@bjerrum1934]. (A *solid* salt of copper can have six ammonia for each copper ion. He says so too, and that two of the six leave easily.)

::: figure fig:stb-copper-high {fig=i2-10-copper-is-too-high width=1}
Left: nickel with six equal neighbours. Right: copper(II) with four near ones and two far ones, above and below. Ideal, not measured. Two en find the four near places. A third would need a place that is not there.
:::

Copper(II) does not hold six neighbours at the same distance. Four come close and two stay far off. With nine d electrons the upper shelf has three, and they cannot be shared out equally between its two orbitals. The ion stretches along one axis, and that lowers its energy. (This has a name and a theorem of its own, by Jahn and Teller, and a later chapter tells more.) The four near places are better than any place at nickel. The bill comes with the fifth and the sixth.

So "copper holds best" is true for the first ligands, and it is not a law for the last ones. *Ask which step.*

## Foretell a number {#sec:stb-foretell}

A rule that orders is good. A rule that foretells is better. Cobalt stands between iron and nickel. Suppose you have no constant for cobalt. Take the mean of its two neighbours.

::: figure fig:stb-foretell {fig=i2-10-foretell-cobalt width=1}
The constant of cobalt(II) with seven ligands. Open rings: the mean of iron and nickel. Full points: the table. The largest error is 0.3 powers of ten.
:::

| Ligand | en | glycine | citrate | NTA | EDTA | salicylate | acetate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mean of Fe and Ni | 5.79 | 5.23 | 6.35 | 11.49 | 18.05 | 7.70 | 1.39 |
| table | 5.5 | 5.07 | 6.19 | 11.67 | 18.17 | 7.43 | 1.38 |

Not bad for one line of arithmetic. The seven constants run over nearly 17 powers of ten, and the guess is never off by more than a factor of two.

This also gives you the *error* of the method, and that is worth as much as the method. If somebody asks for cobalt with an eighth ligand of this kind, you can answer "the mean, and it may be wrong by 0.3". Would it work for copper, from nickel and zinc? For en the mean is 6.5, and the truth is 10.5. A method belongs to the place where it was tested.

::: check chk:stb-order-metals
@fig:stb-check-order has the first constants of four metal ions with the ligand NTA, without their names. They are manganese(II), nickel(II), copper(II) and zinc(II).

1. Which is which? Which two of your answers are the safest?
2. Between which two of the four would you put cobalt(II)?
3. The table has 11.67 for cobalt(II). Foretell iron(II), and say how far off you may be.
:::

::: figure fig:stb-check-order {fig=i2-10-check-order-the-metals width=1}
For @chk:stb-order-metals. NTA is a ligand that holds with one nitrogen and three oxygen atoms.
:::

## Firmly held, and still not there {#sec:stb-soil}

Grasses have trouble with iron. In a soil with much lime nearly all of it lies fast in solid oxides. So a grass gives off a molecule that holds iron, lets it bring iron out of the solid, and takes the whole complex back in.

Scientists in Austria followed this in a soil from Santomera in Spain, with a pH of 7.8 and half of it lime. They added the molecule and measured what it carried. In one run a poison kept the microbes of the soil from eating the molecule. There the iron in it grew for a day, and after that it went down slowly, while copper went on growing. The authors say why: other metals took the molecule, and the strongest rival of iron was copper. After a week two of five molecules in the water held copper [@schenkeveld2014].

::: figure fig:stb-copper-soil {fig=i2-10-copper-in-soil width=1}
One molecule and several metals. A grass gives it off to fetch iron, and in this soil copper is the strongest rival. Drawn as a model, without a scale.
:::

If you had to choose a rival among the ions with charge 2+, you would have named copper as well. The authors name nickel, zinc and cobalt behind it, the right end of our row, and they found less of manganese.

But the rule by itself does not settle such a contest. Iron in this soil is iron(III), so it does not even stand in the row. And a constant says nothing about how much of each metal is there, or how much of it is free. *Who wins depends on the constant and on the amount, and you need both.* How little iron is free in such a soil, @exr:stb-iron-in-soil lets you compute.
