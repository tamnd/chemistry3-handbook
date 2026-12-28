---
title: A few foreign atoms
---

Pure silicon is a poor part. At 300 K copper conducts more than a hundred thousand million times better [@wikipediaresistivityphysics2026], and in silicon each degree changes the number. Nobody could build a lamp from a crystal that has almost no carriers. So a crystal for a job gets carriers *on purpose*, by a few atoms of another element. We say nothing here about how that is done. We ask what the few atoms do, and we count.

## One more, one less {#sec:jnc-one-more}

You met the idea with silicon (@sec:mse-one-more). Each atom of silicon has four outer electrons and holds four neighbours with them. An atom of phosphorus sits in such a place with five. Four go into the bonds, and the fifth is left over. An atom of boron has only three, so one bond has an empty seat (@fig:jnc-one-more).

::: figure fig:jnc-one-more {fig=m3-06-one-more-one-less width=1}
Two foreign atoms in silicon, drawn flat. Left, phosphorus with one electron too many. Right, boron with one empty seat, which is an electron hole.
:::

::: definition def:jnc-dopant (Dopant) {concept=dopant lean="none: a definition of a word, with nothing to prove"}
A **dopant** is a foreign atom that somebody puts into a crystal on purpose, in a small share, because it changes the number of carriers. A *donor* brings one electron more than the bonds need. An *acceptor* brings one less, and so it makes an electron hole.
:::

A crystal in which the electrons carry the current is called *n-type*, from "negative". One with electron holes as carriers is *p-type*, from "positive". These two letters stand on every drawing of a diode. They are easy to read wrongly. An n-type crystal has *no* negative charge. A phosphorus atom that brings a fifth electron also brings a fifteenth proton, and silicon has fourteen. Electron by electron and proton by proton, the crystal is neutral. The letter tells you who *moves*, and says nothing about a charge of the piece.

Is the fifth electron free? Nearly. It is held by a few hundredths of an electronvolt, and that is a small step for warmth. In the picture of bands the donor is a level just below the upper band, and the acceptor is a level just above the lower one (@fig:jnc-levels). For boron in silicon the step is 0.045 eV [@wikipediadoping2026].

::: figure fig:jnc-levels {fig=m3-06-levels-of-a-foreign-atom width=1}
Bands of an n-type and a p-type crystal at room temperature. The donors have given their electrons to the upper band. The acceptors have taken electrons out of the lower one.
:::

The rule does not belong to silicon. Look at gallium nitride, the crystal of the blue lamp. Gallium brings three electrons, nitrogen five, and together they fill four bonds for each atom. Now let silicon with its four electrons take the place of a gallium atom. It has one more than the seat needs, and it is a donor. Let magnesium with its two take the same place. It has one less, and it is an acceptor. So the same silicon atom that is the *host* in one crystal is a dopant in another. What counts is the number of electrons that this seat asks for.

## Count them {#sec:jnc-count}

How much does a small share do? We use $N_\mathrm{D}$ for the number of donors and $N_\mathrm{A}$ for the number of acceptors in one cubic centimetre. Now a new word is needed. When you put a voltage on a crystal, the carriers drift. Their speed grows with the field, and speed divided by field is the *mobility* $\mu_\mathrm{e}$ of the electrons. A mobility of 1000 cm²/(V s) says: in a field of 1 V for each centimetre an electron drifts 1000 cm in a second. The conductivity is then the product of three things: the number of carriers, the charge of each, and their mobility,

$$
\kappa = n_\mathrm{e}\,e\,\mu_\mathrm{e} .
$$ {#eq:jnc-conductivity}

::: example ex:jnc-one-in-a-million (One atom in a million)
*In silicon one atom in a million is phosphorus. How well does the crystal conduct at 300 K?*

*How many are there?* A cubic centimetre of silicon has $4.99 \times 10^{22}$ atoms (@ex:mse-foreign). One in a million is $4.99 \times 10^{16}$. At room temperature nearly each one has given its electron, so $n_\mathrm{e} \approx 5.0 \times 10^{16}$ in a cubic centimetre.

*Compare.* Pure silicon has about $10^{10}$. The dopant makes the number five million times larger.

*The conductivity.* With a round mobility of 1000 cm²/(V s), $\kappa = 5.0 \times 10^{16} \times 1.602 \times 10^{-19} \times 1000 = 8.0$. The unit is A/(V cm), and that is S/cm.

*Back.* The mobility in the cleanest silicon is about 1400 cm²/(V s), and foreign atoms make it smaller. A formula from the encyclopedia gives 817 for this crystal [@wikipediaelectronmobility2026], and then the result is 6.5 S/cm. So "about 8" is good for the first digit only. Copper has $6 \times 10^{5}$ S/cm [@wikipediaresistivityphysics2026]. The crystal with foreign atoms is still far from a metal, and yet it is more than a million times better than pure silicon.
:::

::: figure fig:jnc-one-in-a-million {fig=m3-06-one-in-a-million width=1}
Electrons in the upper band of silicon at 300 K against the share of donors, a model. Both scales go in powers of ten. The flat part on the left is the crystal's own number.
:::

@fig:jnc-one-in-a-million has a flat part and a slope. In the flat part the foreign atoms are too few, and the crystal gives the carriers itself. On the slope each foreign atom gives one electron. Follow the slope upward. The *number* of foreign atoms sets the conductivity, and this is the reason why a factory can order it. Somebody who wants ten times more carriers asks for ten times more atoms. There is an end to it. One foreign atom in ten thousand is already called *heavy* doping [@wikipediadoping2026]. There the levels of the donors begin to run into each other, and the crystal starts to behave like a metal.

What about the electron holes in this crystal? The product of the two numbers stays what it was, at a given temperature (@sec:mse-count-foreign). We write $n_\mathrm{i}$ for the number of electrons in the pure crystal, so

$$
n_\mathrm{e}\,n_\mathrm{h} = n_\mathrm{i}^{2} .
$$ {#eq:jnc-product}

With $n_\mathrm{e} = 5 \times 10^{16}$ and $n_\mathrm{i} = 10^{10}$ in silicon, $n_\mathrm{h}$ is $2 \times 10^{3}$. Two thousand electron holes in a cubic centimetre, among $5 \times 10^{16}$ electrons! Keep this unequal pair in mind. The next section puts such a crystal beside one in which it is the other way round.

## The part that must work in summer and winter {#sec:jnc-steady}

There is a second reason for foreign atoms, and a part cares about it more than about the number. A lamp on a bicycle must work at $-10$ and at $+40$ degrees. In a pure crystal the number of carriers depends strongly on warmth, since each carrier has to be lifted over the gap. In silicon it doubles about every ten degrees.

With a dopant the number stands still (@fig:jnc-heat). Around room temperature all donors have given, and there is nothing more to give. When it gets bitterly cold, the electrons fall back to their donors, and the number drops. When it gets hot enough, the crystal's own pairs catch up with the donors, and the number rises steeply. Between the two lies a wide and flat country, and all parts live there.

::: figure fig:jnc-heat {fig=m3-06-pure-or-doped-with-heat width=1}
Electrons in silicon against temperature, a model. One line is for the pure crystal, the other for $10^{16}$ donors in a cubic centimetre. The bar marks the weather, from $-10$ to $+40\ {}^\circ\mathrm{C}$.
:::

How hot is too hot? In the model the crystal's own number reaches $10^{16}$ at about 710 K, which is near 440 °C. A crystal with a larger gap holds out longer, because its own pairs cost more. This is one job for which a gap of 3.4 eV is better than one of 1.1.

::: check chk:jnc-dopants
::: figure fig:jnc-check-donor {fig=m3-06-check-donor-or-acceptor width=1}
Four foreign atoms and the seats in which they sit, with the number of outer electrons.
:::

1. For each row of @fig:jnc-check-donor say: donor, acceptor or neither.
2. A crystal of silicon has $10^{17}$ acceptors in a cubic centimetre. How many electron holes does it have at 300 K, and how many electrons in the upper band?
3. A friend says: "The n-type piece is charged, so you get a small shock when you touch it." What do you answer?
4. A crystal has $3 \times 10^{16}$ donors and $1 \times 10^{16}$ acceptors in each cubic centimetre. Which carriers does it have, and how many?
:::
