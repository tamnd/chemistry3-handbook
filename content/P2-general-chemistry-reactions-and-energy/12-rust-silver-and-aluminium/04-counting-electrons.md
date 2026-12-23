---
title: Counting electrons
---

In a workshop a spoon and a sheet of silver hang in a solution with silver ions. They are joined to a battery, the spoon to the minus side. After an hour the spoon has a coat of silver, as in @fig:cor-plating-section. How much? The silversmith could take it out and weigh it. We want to know it before.

::: figure fig:cor-plating-section {fig=p2-12-plating-section width=0.85}
A spoon gets its coat. Silver leaves the sheet at the anode and lands on the spoon at the cathode, so the solution keeps its silver. The coat is drawn far too thick.
:::

Go close to the spoon, as in @fig:cor-plating-particles. A silver ion comes out of the water. It has lost one electron some time ago, and here is a metal full of them. It takes one and stays as an atom. The next ion takes the next electron.

::: figure fig:cor-plating-particles {fig=p2-12-plating-particles width=1}
One ion of silver, one electron, one atom of silver. The surface of a real metal is less tidy than this one.
:::

Nothing here is a matter of luck or of skill. One electron makes one atom of silver. An ion of copper has the charge 2+, so it needs two, and aluminium needs three. An electron cannot be split and it cannot be given on credit. So if you know how many electrons came through the wire, you know how many atoms sit on the spoon.

## From amperes to grams {#sec:cor-faraday-law}

You cannot count electrons one by one. You can measure a current in ampere and a time in seconds, and one ampere is one coulomb in each second. That is enough.

::: derivation der:cor-faraday (Mass from charge) {lean="none: a count of electrons with the definition of the mole and of the ampere"}
A steady current $I$ runs for the time $t$. Each ion of a metal with the molar mass $M$ takes $z$ electrons.

*Step 1. The charge.* $Q = It$.

*Step 2. The electrons.* One mole of electrons has the charge $F$, so the amount of electrons is $Q/F$.

*Step 3. The atoms.* It takes $z$ electrons for each atom, so the amount of metal is $n = Q/(zF)$.

*Step 4. The mass.* With $m = nM$:
$$ m = \frac{M\,I\,t}{z\,F}. $$ {#eq:cor-faraday}
We used that every electron finds an ion of this metal. If a part of the current makes hydrogen, the mass is smaller.
:::

::: law law:cor-faraday (Faraday's law of electrolysis) {evidence=xp:cor-tin-1834 lean="none: a law of nature; its evidence is the experiment"}
The mass of a substance that is set free at an electrode is proportional to the charge that has passed. For one coulomb it is $M/(zF)$.
:::

Does it matter how strong the battery is, how large the spoon is, or whether the water is warm? None of this is in the equation. A higher voltage can make the current larger, and then you wait a shorter time. But a coulomb is a coulomb, and it brings the same mass.

::: example ex:cor-copper (An hour at a tenth of an ampere)
A current of \qty{0.100}{A} runs for one hour. How much copper does it bring, and how much silver would it bring?

The charge is $\qty{0.100}{A} \times \qty{3600}{s} = \qty{360}{C}$. In moles of electrons this is
$$ \frac{\qty{360}{C}}{\const[5]{F}} = \qty{3.73e-3}{mol}. $$
Copper needs two for each atom:
$$ m = \frac{\qty{3.73e-3}{mol}}{2} \times \qty{63.55}{g/mol} = \qty{0.119}{g}. $$
Silver needs one, so there are twice as many atoms, and each of them is heavier. The result is $\qty{3.73e-3}{mol} \times \qty{107.87}{g/mol} = \qty{0.402}{g}$.

*Is this much?* An hour has passed and the copper weighs a tenth of a gram. A coat of metal needs a large current or patience.
:::

@fig:cor-mass-against-charge shows the same count for any charge up to 1000 C, and for a third metal.

::: figure fig:cor-mass-against-charge {fig=p2-12-mass-against-charge width=0.85 interactive=amperes-to-grams}
The mass of three metals against the charge. At 360 C the lines give the copper and the silver of @ex:cor-copper, 0.119 g and 0.402 g. The slope is $M/(zF)$.
:::

Aluminium has the flattest line, for two reasons. Its atoms are light, and each one costs three electrons. Keep this in mind for the next section, where somebody must pay for them.

::: pitfall pit:cor-forget-z (The charge of the ion is forgotten)
"0.100 A for an hour is 3.73 mmol of electrons, so it is 3.73 mmol of copper, 0.237 g." The first half of the sentence is right. The second half counts one electron for each atom, and $\ce{Cu^2+}$ takes two. The mistake doubles the mass, and for aluminium it makes it three times too large. Write the half with its electrons before you compute anything.
:::

## Faraday's tin {#sec:cor-tin}

Michael Faraday did not know what an electron is. Nobody did. He knew only that the current from his battery could take substances apart, and he asked whether it does so by a fixed measure. In the first weeks of 1834 he told the Royal Society what he had found. He also needed new words for it, asked two friends for help, and gave us *electrode*, *anode*, *cathode*, *electrolyte* and *ion* [@faraday1849, paragraphs 662 to 665].

::: experiment xp:cor-tin-1834 (One current through tin and water)
Faraday melted tin chloride in a glass tube with a knob of platinum wire at its bottom. He let a current go through the melt, and the *same* current through water, where he caught the gas. The wire weighed 20 grains before and 23.2 grains after, so 3.2 grains of tin had come. The gas had a volume of 3.85 cubic inches, which is 0.49742 grain of water [@faraday1849, paragraphs 789 to 791].

He compared the two. If 0.49742 goes with 3.2, then 9 of water goes with
$$ 9 \times \frac{\qty{3.2}{}}{\qty{0.49742}{}} = \qty{57.9}{} $$
of tin. The books of chemistry of his time had 58 or 57.9 for it. The mean of four such experiments was 58.53.
:::

Why 9, and not 18? Because he compared masses that go with one electron, without knowing it. A molecule of water gives two electrons, and half of 18 is 9. The ion in melted tin chloride is $\ce{Sn^2+}$, and half of 118.7 is 59.4. The number of his books was a little low, and the mean of his four experiments was closer to our value than the books were.

::: example ex:cor-tin (Faraday's tin with our numbers)
One grain is \qty{0.0648}{g}. How much tin do we expect from Faraday's water?

The water was $0.49742 \times \qty{0.0648}{g} = \qty{0.0322}{g}$, which is \qty{1.79e-3}{mol}. It gives two electrons for each molecule, so the charge was
$$ Q = 2 \times \qty{1.79e-3}{mol} \times \const[5]{F} = \qty{345}{C}. $$
The same charge brings
$$ m = \frac{\qty{118.7}{g/mol} \times \qty{345}{C}}{2 \times \const[5]{F}} = \qty{0.212}{g} $$
of tin. He found 3.2 grains, which is \qty{0.207}{g}. The difference is two percent. The last digit of his 3.2 can hide nearly as much.
:::

Then he made the plus side of tin too. Now the metal dissolved at one end and came out at the other, and the anode had lost "precisely as much" as the cathode had gained [@faraday1849, paragraph 819]. This is the silver sheet and the spoon.

## A balance that weighs a mole of electrons {#sec:cor-coulometer}

Turn the equation round. If you know the mass, the current and the time, then
$$ F = \frac{M\,I\,t}{z\,m}. $$ {#eq:cor-f-from-mass}
All you need is a piece of silver, a clock, a current that does not change and a good balance. How good can this be?

In the 1950s four people at the National Bureau of Standards in Washington tried to find out. They did not weigh a coat, because a coat can hold drops of the solution inside. They weighed the *sheet*. In @fig:cor-coulometer-1960 the silver is the anode. It goes into dilute perchloric acid, and what is missing at the end was carried away by the current [@craig1960].

::: figure fig:cor-coulometer-1960 {fig=p2-12-coulometer-1960 width=1}
The cell of 1960, drawn with the sizes that the paper gives. Two bent tubes keep the silver ions away from the platinum. The heights of the tubes and of the liquids are ours.
:::

::: example ex:cor-faraday-1960 (One day in June 1958)
On 18 June 1958 a current of \qty{0.2036390}{A} ran for \qty{17999.998}{s}, five hours. With their small corrections the authors give the charge as \qty{3665.4962}{C}. The sheet had lost \qty{4.097935}{g} of silver. What is $F$?

The silver was
$$ n = \frac{\qty{4.097935}{g}}{\qty{107.8682}{g/mol}} = \qty{0.03799020}{mol}, $$
and each atom gave one electron. So
<!-- chb:allow U008 the number is the result of this measurement and not the constant -->
$$ F = \frac{\qty{3665.4962}{C}}{\qty{0.03799020}{mol}} = \qty{96485.3}{C/mol}. $$
:::

The table of their paper has 31 runs from 19 months, and @fig:cor-faraday-runs has every one. The points jump by a few coulombs around 96,486. That is a scatter of 2 parts in 100,000. The authors looked for everything that could be wrong with their weights, clocks and standards. They corrected the runs in which the silver still held a trace of hydrogen, and gave their final value with an error. With the molar mass of silver of today it is $96{,}485.6 \pm 1.6$ C/mol. In @lab:cor-silver-1960 you decide yourself what to do with these runs.

::: figure fig:cor-faraday-runs {fig=p2-12-faraday-runs width=1}
The Faraday constant from each of the 31 runs, computed from the data of [@craig1960] with 107.8682 g/mol for silver. Filled: silver from the United States Mint. Open: silver that the authors purified themselves. The line is the value of today.
:::

If you open the paper, you will find another number, 96,490.0 on one scale and 96,516.5 on another. Nothing is wrong. In 1960 chemists and physicists had two different scales for the mass of an atom, and we use neither of them now. A number like this is only as good as the molar mass that stands beside it.

Silver does not measure $F$ any more. Later values came from many different experiments that were fitted together, and @fig:cor-faraday-through-time shows the doubt [@nist2026f]. It became smaller, but not at every step: the value of 2002 has twice the doubt of 1998. In 2019 it became zero. Since then the charge of one electron and the number of particles in a mole have fixed values by agreement. Their product is fixed too: $F = \const[10]{F}$, with more digits that follow from the two [@codata2022].

::: figure fig:cor-faraday-through-time {fig=p2-12-faraday-through-time width=0.8}
How well the Faraday constant was known. Each step of the scale is a factor of ten. The point of 1960 stands for ±2.4 C/mol, the doubt that the authors printed. It also counts how well the molar mass of silver was known then, and our ±1.6 does not. After 2019 there is nothing left to draw.
:::

So the experiment of 1960 has changed its meaning. If somebody did it again today, it would not test $F$. It would test the balance, the clock, the ammeter and the purity of the silver. @lab:cor-copper-plates finds a bad ammeter in this way, with two plates of copper.

::: check chk:counting-electrons
1. The same current goes through a solution of $\ce{Ag+}$ and then through one of $\ce{Cu^2+}$. At the end 1.08 g of silver has come. How much copper is there, about?
2. You double the voltage of the source and the current becomes three times as large. What happens to the mass that one coulomb brings?
3. On a spoon there is less silver than @eq:cor-faraday says. Give two reasons that do not break the law.
4. In the cell of 1960 small grains of silver fell off the sheet and lay on the bottom. The authors collected and weighed them. If they had forgotten them, would their $F$ be too large or too small?
:::

You can now put a price on a metal. Three moles of electrons for each mole of aluminium, only 27 g: that is much charge for little metal. The rung of aluminium stands high on the ladder, so each coulomb must be lifted far. This is why it once cost as much as silver. The next section goes to the place where it became a metal for cans.
