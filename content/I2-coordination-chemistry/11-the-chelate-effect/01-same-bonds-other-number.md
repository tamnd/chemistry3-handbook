---
title: Same Bonds, Another Number
---

Two violet solutions stand side by side. In one, nickel has six ammonia. In the other it has three en. You see a small difference of colour and nothing else. The table sees a difference of nine powers of ten.

## Six nitrogens, twice {#sec:che-six-nitrogens}

::: figure fig:che-three-views {fig=i2-11-three-views-violet width=1}
What you see, what we think is there, and what we write. The colours of the two solutions are drawn, not measured.
:::

Look at the lengths first, because a common answer dies here.

::: figure fig:che-lengths {fig=i2-11-same-atoms-same-length width=1}
The distance from nickel to nitrogen in two crystals. The axis starts at 200 pm. Six ammonia at 173 K [@cod2010746], three en at 293 K [@cod2300357].
:::

"The chelate holds more strongly because its bonds are stronger." If they were much stronger, they would be shorter. As a rule a stronger bond between the same two kinds of atom is a shorter one. Here the difference is 0.6 pm, and it goes the other way: the bonds in the stronger complex are a trace *longer*.

This is no proof that the bonds are equal to the last kJ/mol. Lengths are a rough balance for bond strength, and we shall find later that the heat has something to say. But nobody who has seen these two numbers will look for 700 million in the length of a bond.

## One number from two {#sec:che-one-from-two}

Now the constants. For nickel(II) in water, at an ionic strength of 0 and 25 °C:

- six ammonia: $\log\beta_6 = 8.73$ [@phreeqcllnl2026];
- three en: $\log\beta_3 = 17.60$ [@phreeqcminteq2024].

::: figure fig:che-towers {fig=i2-11-two-towers-of-log-beta width=1}
The two complexes as stairs. The steps of en are 7.32, 6.18 and 4.10. For ammonia the free file has only the second and the sixth stair, 5.06 and 8.73.
:::

We want the constant of the exchange, in which three en come and six ammonia go. Nobody has to measure it. It is hidden in the two we have.

::: derivation der:che-gain (The gain from two constants) {lean="none: a line of algebra with logarithms, checked by the script of the chapter"}
Write the two complexes as made from the bare parts:

$$\beta_3 = \frac{[\ce{Ni(en)3}]}{[\ce{Ni}][\ce{en}]^3}, \qquad \beta_6 = \frac{[\ce{Ni(NH3)6}]}{[\ce{Ni}][\ce{NH3}]^6}$$

Divide the first by the second. The free nickel falls out:

$$K = \frac{\beta_3}{\beta_6} = \frac{[\ce{Ni(en)3}]\,[\ce{NH3}]^6}{[\ce{Ni(NH3)6}]\,[\ce{en}]^3}$$

This is the constant of the exchange. With $\Delta G^\circ = -RT\ln K$:

$$\Delta\Delta G^\circ = -RT\ln 10\,(\log\beta_3 - \log\beta_6)$$

*What was assumed.* Both constants belong to the same water: the same temperature, the same ionic strength, the same choice of the concentration that counts as 1.
:::

::: example ex:che-nickel-gain (Nickel, six against three)
*The question.* How large is the gain for nickel?

*The powers of ten.* $17.60 - 8.73 = 8.87$, so $K = 10^{8.87} = 7.3 \times 10^8$.

*In kJ/mol.* $-5.708 \times 8.87 = -50.6$.

*In words.* Three rings are worth 50.6 kJ/mol together, about 17 for each. A hydrogen bond in water is worth something of this size.

*Test another way.* From the two single values: $-5.708 \times 17.60 = -100.5$ and $-5.708 \times 8.734 = -49.9$. The difference is −50.6.
:::

::: definition def:che-chelate-effect (Chelate effect) {lean="none: a definition, with nothing to prove"}
The **chelate effect** is the extra stability of a complex with rings over a complex of the same metal with the same number of similar donor atoms that hang on separate molecules. It is given as the difference of the two values of $\log\beta$, or as the free energy that belongs to it.
:::

The word *similar* carries a load. The nitrogen of en has a carbon atom beside it and the nitrogen of ammonia has none. They are alike and not the same. We come back to this, because it is where a part of the heat hides.

## Is it only nickel? {#sec:che-only-nickel}

A single example can be a freak. So take the neighbours. For four nitrogen atoms, that is four ammonia against two en, the same files give:

| Metal | $\log\beta$ with 4 $\ce{NH3}$ | $\log\beta$ with 2 en | Gain in powers of ten | Factor |
| --- | --- | --- | --- | --- |
| copper(II) | 12.4 | 19.6 | 7.2 | 17 million |
| zinc(II) | 8.37 | 10.6 | 2.2 | 170 |
| cadmium(II) | 7.29 | 9.9 | 2.6 | 410 |

(The value for copper with ammonia is computed from the tables of heats and free energies that the American bureau of standards printed in 1982 [@wagman1982]. The others are from the files. Cadmium is a poison that the body keeps for decades [@atsdrcadmium2026], so here it is a row of numbers and nothing else.)

The gain is there each time, and it is never the same. Zinc is an odd case. With four ammonia it is a tetrahedron, and en may well give it other neighbours and another shape. So the two complexes differ in more than the rings, and a small gain there tells us little.

::: check chk:che-gain
@fig:che-check-copper shows four cards for copper. Which two do you need for the gain, and what is it in kJ/mol?
:::

::: figure fig:che-check-copper {fig=i2-11-check-gain-for-copper width=1}
Four cards with constants for copper(II). Two belong to the question, one belongs to other water, and one to another number of hands.
:::

## Which table? {#sec:che-which-table}

We took the ammonia from one file and the en from another. Is that allowed? Both files say that they give values at an ionic strength of 0, so in principle yes. In practice each table has chosen among old measurements, and two tables can choose differently.

So look how far the answer moves when we change the table.

::: figure fig:che-three-tables {fig=i2-11-three-tables-three-numbers width=1}
The gain of nickel from three choices. The last row mixes two kinds of water and is a trap.
:::

With the ammonia of the tables of 1982 the gain is 8.65. With our files it is 8.87. The third row is the way it was often done. Jannik Bjerrum's own numbers of 1945 are 18.61 for three en and 8.74 for six ammonia [@bjerrum1945]. They look like a perfect pair, one man, one book. But the en was measured in water with 1 mol/L of potassium chloride and the ammonia in water with 2 mol/L of an ammonium salt. Their difference, 9.87, is a power of ten too large, and the two different waters have made it.

A difference of two constants is only as good as the worse of them, and only if both belong to the same water. So we shall say "about nine powers of ten" and "about 50 kJ/mol", and not pretend that the digits after the point are safe.

**Look back.** You have one number, 8.87, and you know that lengths do not explain it. Which quantity of the exchange have you not looked at yet? Count the particles on both sides of the arrow before you turn the page.
