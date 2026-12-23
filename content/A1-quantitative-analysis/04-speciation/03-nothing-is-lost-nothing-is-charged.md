---
title: Nothing Is Lost, Nothing Is Charged
---

In a litre of water, in an open jug, are 9.6 g of citric acid and 1.7 g of baking soda. That is 0.050 mol of the acid and 0.020 mol of the soda. It fizzed at first, and now it is quiet. What is in the glass?

Write down every particle that you can think of: $\ce{H2O}$, $\ce{H3O+}$, $\ce{OH-}$, $\ce{Na+}$, four forms of citric acid, and $\ce{CO2}$, $\ce{HCO3-}$ and $\ce{CO3^2-}$ from the soda. That makes eleven. There is always plenty of water, and the sodium is as much as you put in, but nine concentrations are unknown. Still, you know what went in. And you know that the glass does not give you an electric shock when you lift it. These two sentences do more than they seem to. A bookkeeper would open two accounts with them (@fig:spc-two-accounts).

::: figure fig:spc-two-accounts {fig=a1-04-two-accounts width=1}
Two accounts for one glass. The left one asks where the material went, the right one whether plus and minus are equal. Both must close.
:::

## The account of the material {#sec:spc-mass}

The first account is about atoms. Whatever the citric acid does in the water, each molecule is still there in one of its four forms:
$$ [\mathrm{H_3Cit}] + [\mathrm{H_2Cit^-}] + [\mathrm{HCit^{2-}}] + [\mathrm{Cit^{3-}}] = \qty{0.050}{} . $$ {#eq:spc-mass-citric}
Sodium has only one form, so its line is short: $[\ce{Na+}] = 0.020$. A line of this kind is called a *balance of mass*, although it counts moles.

And the carbon of the soda? You would like to write $[\ce{CO2}] + [\ce{HCO3-}] + [\ce{CO3^2-}] = 0.020$. But you heard it fizz. Some of the $\ce{CO2}$ is in the kitchen by now, and nobody weighed it. An account closes only if you know of every door. For this line there is an open window, and the honest thing is to say that you do not know the total. We shall see in a moment that it does no harm here.

So before you write a balance of mass, ask three questions. What went in? Can it leave, as a gas, as a solid at the bottom, or into another layer? And in which forms can it be? The mistakes are nearly always in the third answer. A form that you forget is not zero because you forgot it.

## The account of the charge {#sec:spc-charge}

The second account needs no list of what went in. It needs only a look at the charge of each particle.

::: law law:spc-charge-balance (The balance of charge) {evidence=xp:spc-water-analysis lean="none: an empirical law; the evidence is the experiment"}
In a solution the plus charges and the minus charges are equally many. Multiply the concentration of each ion by the number of its charges, and add:
$$ \sum_{\text{plus ions}} z\,[\text{ion}] = \sum_{\text{minus ions}} \lvert z\rvert\,[\text{ion}] . $$ {#eq:spc-charge-balance}
:::

For the lemonade with soda it reads
$$ [\ce{Na+}] + [\ce{H3O+}] = [\mathrm{H_2Cit^-}] + 2\,[\mathrm{HCit^{2-}}] + 3\,[\mathrm{Cit^{3-}}] + [\ce{HCO3-}] + 2\,[\ce{CO3^2-}] + [\ce{OH-}] . $$ {#eq:spc-charge-lemonade}

Look for the particles that are missing. $\mathrm{H_3Cit}$, $\ce{CO2}$ and $\ce{H2O}$ have no charge, so this account does not know them. This is why the open window did no harm. At the pH of a lemonade nearly all of the carbonate is $\ce{CO2}$, and an uncharged molecule may stay or go, the balance of charge is the same.

The factors 2 and 3 are where people slip. Why does $\mathrm{HCit^{2-}}$ count twice here and once in the account of the material? Because the questions differ. "How many molecules?" One. "How many charges?" Two (@fig:spc-counts-double).

::: figure fig:spc-counts-double {fig=a1-04-what-counts-double width=1}
One particle, two questions. The same five ions count as five in the account of the material and as nine in the account of the charge.
:::

@fig:spc-lemonade-soda is a small piece of the glass. Count the charges before you read the caption.

::: figure fig:spc-lemonade-soda {fig=a1-04-lemonade-with-soda width=1}
A piece of the lemonade with soda, without the water. There are 60 sodium ions and 3 oxonium ions, so 63 plus charges. Of the 150 particles of citric acid 88 are whole, 61 have lost one proton and one has lost two. That makes 61 + 2 = 63 minus charges.
:::

## How equal is equal? {#sec:spc-how-equal}

Is the balance only roughly true? Suppose that a litre of solution had one millionth of a millimole too much of plus charge. That is $10^{-9}$ mol, far less than any balance or burette would notice. Take the litre as a ball with a radius of 6.2 cm. The charge is $10^{-9} \times 96{,}485 = 9.6 \times 10^{-5}$ coulomb, and a ball of this size with this charge has a voltage of 14 million volts against the ground. Lightning would strike from your glass into the table.

::: derivation der:spc-fourteen-million (The voltage of a spare nanomole) {lean="none: an estimate on paper"}
A ball of radius $r$ that carries the charge $Q$ has the voltage $U = Q/(4\pi\varepsilon_0 r)$. A litre is $10^{-3}$ m³, so $r = (3 \times 10^{-3}/4\pi)^{1/3} = 0.062$ m. With $1/(4\pi\varepsilon_0) = 8.99 \times 10^{9}$ V m/C,
$$ U = \frac{\qty{8.99}{} \times 10^{9} \times \qty{9.65}{} \times 10^{-5}}{\qty{0.062}{}} = \qty{1.4}{} \times 10^{7}\ \text{V}. $$ {#eq:spc-volts}
:::

So the plus and the minus in a glass are equal to more digits than we shall ever write down. This is the most exact equation in the chapter. The constants have an uncertainty, the weighed mass has one, and the balance of charge has practically none.

It also makes a good test. If somebody measures all ions of a water, the two sums must come out equal. If they do not, the water is not to blame. A number is wrong, or an ion was forgotten.

::: experiment xp:spc-water-analysis (Three waters and their two sums)
The United States Geological Survey analyses the water of rivers, wells and springs, and John Hem collected many of the reports in a book [@hem1985, Tables 17 and 18]. We took three of them and added the charges. The unit is a millimole of charge in a litre.

| Water | Plus, metals only | Minus, without hydroxide | $\ce{H+}$ or $\ce{OH-}$ | The two sums |
| --- | --- | --- | --- | --- |
| Salt River, Arizona, mean of a year | 10.22 | 10.18 | not listed | 10.22 and 10.18 |
| Lemonade Spring, New Mexico, pH 1.9 | 21.94 | 32.85 | 12.6 plus | 34.54 and 32.85 |
| spring at Red Mountain, California, pH 11.78 | 4.20 | 0.93 | 3.10 minus | 4.20 and 4.03 |

The river closes to half a percent, with nine different ions in the sums. The two springs seem to break the law, until you put in the ion that the water itself made. Then the first closes to 5 percent and the second to 4 percent (@fig:spc-three-waters).
:::

::: figure fig:spc-three-waters {fig=a1-04-three-waters width=1}
The two sums of three waters, from the analyses in [@hem1985]. In the two springs the account closes only with $\ce{H+}$ or $\ce{OH-}$ (striped).
:::

How well should it close? Hem gives a rule for ordinary water with 250 to 1000 mg of dissolved matter in a litre. If the work was careful, the two sums differ by not more than 1 or 2 percent of their total [@hem1985, p. 164]. In Lemonade Spring they differ by 1.69, which is 2.5 percent of the total of 67.4. Hem divides by the sum of both sides, so his percent is about half of the 5 percent above.

What may be wrong in Lemonade Spring? The weak number is the 12.6. Nobody measured this amount. It was computed from the pH, and a pH of 1.9 can mean everything from 1.85 to 1.95. That is a range from 14.1 to 11.2 mmol/L, and it is wider than the gap. One form is also missing in the report. Hem notes that a good part of the acidity of this water sits in $\ce{HSO4-}$ [@hem1985, p. 110], which has one charge and not two. If you count it, the minus side gets smaller and the gap wider. So the balance points at the pH, and not at the sulfate.

This is what the balance of charge can do for you. It finds slips of the hand, it shows which number is weaker than it looks, and it asks for forms that are not on the list. When the two sums agree to the last digit, be careful, too. Many old reports did not measure the sodium at all. They took what was missing in the sum and called it sodium.

## The water gives too {#sec:spc-water-gives}

In @eq:spc-charge-lemonade stands $[\ce{OH-}]$, although nobody put any hydroxide into a lemonade. It comes from the water, and it is tied to $h$ by $K_\mathrm{w}$:
$$ [\ce{OH-}] = \frac{K_\mathrm{w}}{h} . $$ {#eq:spc-hydroxide}
At pH 3 this is $10^{-11}$, and you lose nothing if you forget it. But it is a bad habit. In a thin solution, and in every solution near pH 7 and above, the water's own ions decide the result (@fig:spc-water-gives). Write the term down each time, and drop it only when you see that it is small.

::: figure fig:spc-water-gives {fig=a1-04-water-gives-too width=1}
Who made the charges? Left, ethanoic acid with 0.1 mol/L: practically every oxonium ion has an ethanoate ion as its partner. Right, the same acid with $10^{-7}$ mol/L: about four of ten oxonium ions have a hydroxide as their partner, and it came from the water.
:::

## Move the pH until the account closes {#sec:spc-close}

Now the two accounts can work together. The shares of @sec:spc-four-curves turn every form into $\alpha_i\,c_\mathrm{T}$, so the minus charge of the citric acid is
$$ [\mathrm{H_2Cit^-}] + 2\,[\mathrm{HCit^{2-}}] + 3\,[\mathrm{Cit^{3-}}] = (\alpha_1 + 2\alpha_2 + 3\alpha_3)\,c_\mathrm{T} = \bar{z}\,c_\mathrm{T} . $$ {#eq:spc-charge-of-acid}
There is the mean charge again. For any pH that you guess, you can compute both sides of the balance. Three guesses for the lemonade with soda are in @fig:spc-charge-bars and in the table, and in @fig:spc-bars-match you can make your own.

| Guess pH | plus: $[\ce{Na+}] + h$ | $\bar{z}$ | minus: $\bar{z}\,c_\mathrm{T}$ | what is wrong |
| --- | --- | --- | --- | --- |
| 2.50 | 0.0232 | 0.193 | 0.0096 | not enough minus, the pH is higher |
| 2.97 | 0.0211 | 0.421 | 0.0210 | it closes |
| 3.50 | 0.0203 | 0.750 | 0.0375 | too much minus, the pH is lower |

::: figure fig:spc-charge-bars {fig=a1-04-charge-bars width=1}
The two sums at three guesses of the pH, in mol/L. Only one guess closes the account.
:::

::: figure fig:spc-bars-match {fig=a1-04-bars-must-match interactive=bars-must-match width=1}
Close the account yourself. In print you see the glass with 0, 0.020 and 0.100 mol/L of sodium, each at its own pH. In the web edition you choose the acid and the sodium, and you move the pH until the bars are equal.
:::

The pinch of soda took the pH from 2.24 to 2.97. Nobody looked at a reaction, and nobody asked which proton went to which hydrogencarbonate. We asked only what is charged.

## Count protons from a starting line {#sec:spc-proton-balance}

There is a shorter account for people who like shortcuts. It counts only protons. Choose a starting line: the particles that you put into the water, and the water. Then each proton that someone has taken up must have been given by someone else.

::: definition def:spc-proton-balance (Proton balance) {lean="none: a definition, with nothing to prove"}
A **proton balance** sets two numbers equal, both counted from the particles that were put in and from water: the protons that have been taken up, and the protons that have been given away. A particle that gave two protons counts twice.
:::

Citric acid goes into water. The starting line is $\mathrm{H_3Cit}$ and $\ce{H2O}$. Only the water can take a proton up, and it becomes $\ce{H3O+}$. Protons were given by the acid, once, twice or three times, and by the water that became $\ce{OH-}$:
$$ [\ce{H3O+}] = [\mathrm{H_2Cit^-}] + 2\,[\mathrm{HCit^{2-}}] + 3\,[\mathrm{Cit^{3-}}] + [\ce{OH-}] . $$ {#eq:spc-proton-citric}
This is the balance of charge without the sodium. For a salt it saves more.

::: example ex:spc-soda-alone (Baking soda in water)
Baking soda is dissolved in water, and nothing escapes. The starting line is $\ce{HCO3-}$ and $\ce{H2O}$. A $\ce{HCO3-}$ that takes a proton up becomes $\ce{CO2}$ and water. One that gives its proton away becomes $\ce{CO3^2-}$. So
$$ [\ce{H3O+}] + [\ce{CO2}] = [\ce{CO3^2-}] + [\ce{OH-}] . $$
The sodium is not there, and the hydrogencarbonate is not there either, although there is more of it than of anything else.

You get the same line from the two accounts. The balance of charge is $[\ce{Na+}] + [\ce{H3O+}] = [\ce{HCO3-}] + 2\,[\ce{CO3^2-}] + [\ce{OH-}]$, and the balance of mass is $[\ce{Na+}] = [\ce{CO2}] + [\ce{HCO3-}] + [\ce{CO3^2-}]$. Put the second into the first, and $[\ce{HCO3-}]$ cancels.
:::

The proton balance says at a glance what a solution of a middle form does. A few of the ions take protons and about as many give them, so the pH lies about half way between the two constants, here near $(6.35 + 10.33)/2 = 8.34$. If you ever doubt a proton balance, write the two accounts and subtract. They are longer, and it is harder to make a mistake in them.

::: check chk:spc-find-the-fault
1. @fig:spc-check-fault has four balances of charge. Each is wrong in one place. Find the four faults.
2. A solution holds 0.10 mol/L of sodium chloride and 0.050 mol/L of calcium chloride, $\ce{CaCl2}$. Write the balance of mass for chloride and the balance of charge, and check with numbers that they agree.
3. Sodium ethanoate is dissolved in water. What is the starting line, and what is the proton balance?
:::

::: figure fig:spc-check-fault {fig=a1-04-check-find-the-fault width=1}
For the check. Four solutions, and a balance of charge for each, written in a hurry.
:::

You closed the account of the lemonade with three guesses, and one of them happened to be right. How do you find the right guess for a glass that you have never seen? And how do you know that there is not a second one?
