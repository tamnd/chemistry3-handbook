---
title: In the cell
---

No fire burns in you, and no carbon takes oxygen from a stone at 37 °C. Yet your cells run reactions uphill all day long. The first thing that a cell does with sugar is one of them: it hangs a phosphate group on it. The sugar then has a charge, and it can no longer slip out through the wall of the cell.

$$ \text{glucose} + \text{phosphate} \to \text{glucose 6-phosphate} + \ce{H2O} \qquad \Delta G'^\circ = \qty{+12}{kJ/mol} $$ {#eq:cou-sugar}

The small stroke at the $G$ is a habit of biochemistry. It says that the pH is held at 7, that water has the activity 1, and that a name such as "phosphate" stands for all its charged forms together. Dissolved substances have 1 mol/L as their standard, and the temperature is 25 °C. All the algebra of this chapter stays as it was.

The number is positive. Now the reaction that pays for it. ATP is a molecule with three phosphate groups in a row, and water can take off the last one [@milo2015a]:

$$ \text{ATP} + \ce{H2O} \to \text{ADP} + \text{phosphate} \qquad \Delta G'^\circ = \qty{-31}{kJ/mol} $$ {#eq:cou-atp}

::: example ex:cou-glucose (Sugar gets its phosphate)
Inside the border are glucose, ATP and what they become, in water of pH 7 at 25 °C. How large is $K$ with ATP and without it?

*The sum.* Add @eq:cou-sugar and @eq:cou-atp. Water and phosphate stand on both sides and drop out:
$$ \text{glucose} + \text{ATP} \to \text{glucose 6-phosphate} + \text{ADP} \qquad \Delta G'^\circ = 12 - 31 = \qty{-19}{kJ/mol}. $$ {#eq:cou-hexokinase}

*The constants.* At $T = \qty{298.15}{K}$ we have $RT = \qty{2.479}{kJ/mol}$, and
$$ e^{-12/\qty{2.479}{}} = \qty{0.0079}{}, \qquad e^{31/\qty{2.479}{}} = \qty{2.7}{} \times 10^5, \qquad e^{19/\qty{2.479}{}} = 2100. $$
And the product of the first two is 2100, as @eq:cou-multiply says.

*What it means for the sugar.* A cell of a bacterium has about 10 mM of free phosphate, 3 mM of ATP and 0.4 mM of ADP [@milo2015a]. Without ATP the balance would be
$$ \frac{[\text{glucose 6-phosphate}]}{[\text{glucose}]} = \qty{0.0079}{} \times \qty{0.010}{} = 8 \times 10^{-5}. $$
With ATP it is $2100 \times 3/0.4 = 1.6 \times 10^4$. The ratio is larger by a factor of $2 \times 10^8$. The three energies are drawn in @fig:cou-glucose-and-atp.

*How sure?* The source rounds to 1 kJ/mol, and at 25 °C that is a factor of 1.5 in each constant. We may trust the powers of ten.
:::

::: figure fig:cou-glucose-and-atp {fig=p3-14-glucose-and-atp width=0.9}
The step of the sugar goes up, the step of ATP goes down by more, and the sum goes down. All values are standard values at pH 7 and 25 °C.
:::

## Handed over, never let go {#sec:cou-handed-over}

Remember the condition. What do these two reactions share? On paper it is the phosphate: @eq:cou-atp makes it and @eq:cou-sugar uses it. But suppose that a cell let water split its ATP, and left it to the sugar to pick up the free phosphate. The free phosphate in the cell stands at 10 mM before and after, so the sugar would notice nothing. The ratio would stay at $8 \times 10^{-5}$, and the 31 kJ/mol would be lost, with nothing pulled.

So the cell does not do that. The enzyme hexokinase holds the ATP and the sugar side by side, and the phosphate group goes from the one to the other directly (@fig:cou-transfer-not-burst). It is never free. @eq:cou-hexokinase is what happens, and @eq:cou-sugar and @eq:cou-atp are two lines of bookkeeping. The enzyme does not change any energy. It makes one road easy, and it leaves the wasteful road, ATP with water, as slow as before.

::: figure fig:cou-transfer-not-burst {fig=p3-14-transfer-not-burst width=1}
The group moves in one step. An oxygen atom of the sugar comes to the last phosphorus atom of ATP while the old partner leaves. Below: the same energies used by water, with the phosphate lost in the pool.
:::

You can read a table of such numbers as a ladder. It tells how far a phosphate group goes down when water takes it from its carrier. This is about 60 kJ/mol for a substance with the short name PEP, 31 for ATP, 24 for diphosphate, and 12 for the sugar [@milo2015b]. A carrier can hand its group to every carrier that stands lower (@fig:cou-ladder-of-phosphates). ATP stands in the middle. This is why it can be loaded by some reactions and pay for others.

::: figure fig:cou-ladder-of-phosphates {fig=p3-14-ladder-of-phosphates width=0.9}
How much Gibbs energy is given off when water takes a phosphate group from four carriers. Standard values at pH 7.
:::

Where does the energy of ATP come from? Not out of a bond that bursts. Breaking a bond costs energy, always. Water breaks one bond of ATP and makes new ones, and the products bind water better and share their charges over more room. @sec:hea-atp has the heat of the same reaction, −20.5 kJ/mol. Here we have −31, and the rest comes from the entropy.

## The price in a real cell {#sec:cou-cell-price}

The −31 kJ/mol is for 1 mol/L of everything. No cell has that. A 1 M solution of ATP would be a syrup with half a kilogram in each litre. What does ATP pay at the strengths of a living cell?

::: example ex:cou-atp-in-the-cell (What ATP pays)
Inside the border is the water of a bacterium at 37 °C. We take the strengths from above, 3 mM ATP, 0.4 mM ADP and 10 mM phosphate, and −31 kJ/mol. The value of 25 °C is good enough here.

$$ Q_\mathrm{r} = \frac{\qty{0.0004}{} \times \qty{0.010}{}}{\qty{0.003}{}} = \qty{1.33}{} \times 10^{-3} $$
$$ \Delta G' = -31 + \qty{0.008314}{} \times \qty{310.15}{} \times \ln(\qty{1.33}{} \times 10^{-3}) = -31 - \qty{17.1}{} = \qty{-48}{kJ/mol}. $$

*Compare.* Our source gives −47 kJ/mol as a value from the literature for a growing bacterium. In a table of its own it has −54 for our strengths, because it starts there from −37.6 and not from −31. How much magnesium and salt is in the water makes this difference. So the honest answer is "about 50 kJ/mol".
:::

So in a cell ATP pays half as much again as under standard conditions. Look at where it comes from. $K$ is $2.7 \times 10^5$ and $Q_\mathrm{r}$ is $1.3 \times 10^{-3}$. The cell keeps the reaction 200 million times away from its balance, and this distance is the payment: $\Delta G' = -RT\ln(K/Q_\mathrm{r})$. It is the same $2 \times 10^8$ that came out for the sugar, and that is no accident. The shift of the ratio *is* the distance of ATP from its balance. @fig:cou-cell-price has the payment for other ratios.

::: figure fig:cou-cell-price {fig=p3-14-cell-price width=1 interactive=cell-price}
What 1 mol of ATP pays at 37 °C against the ratio of ATP to ADP, for three strengths of phosphate. The dot is the bacterium of the example.
:::

Now you can see what would happen in a cell that has come to rest. $Q_\mathrm{r}$ would be equal to $K$, and ATP would pay nothing, although its bonds are the same as ever. A cell at balance is dead. The energy is in the distance, and food keeps up the distance. In a resting muscle it is larger still (@fig:cou-standard-and-cell).

::: figure fig:cou-standard-and-cell {fig=p3-14-standard-and-cell width=0.85}
Two parts of the payment at 37 °C: the standard value, and what the strengths in the cell add. Bacterium and resting muscle, with strengths after [@milo2015a].
:::

## A difference can pay too {#sec:cou-ion-gradient}

A cell has a second purse. Outside a cell of an animal there is much sodium, inside there is little. Take 150 mM and 10 mM [@milo2015c]. The inside of the wall also has a negative voltage against the outside, some −70 mV in many nerve cells [@milo2015d]. When 1 mol of $\ce{Na+}$ comes in at 37 °C, it goes down in both ways:

$$ \Delta G = RT\ln\frac{10}{150} + F \times (\qty{-0.070}{V}) = -\qty{6.98}{} - \qty{6.75}{} = \qty{-13.7}{kJ/mol}. $$ {#eq:cou-sodium}

A protein in the wall lets the sodium in only together with a molecule of sugar (@fig:cou-ion-gradient-pays). The two crossings share the protein, and so they are one process with one $\Delta G$. To bring sugar in against a hundred times higher strength costs $RT\ln 100 = \qty{11.9}{kJ/mol}$. One sodium ion pays for it. Nothing here was burned and no bond changed. A difference of $\mu$ that can only relax through a gate can pull something else through the same gate.

::: figure fig:cou-ion-gradient-pays {fig=p3-14-ion-gradient-pays width=0.9}
Sodium goes down and takes a sugar up. The gate turns only when both are on it.
:::

::: check chk:in-the-cell
1. @fig:cou-check-atp shows three steps with their standard values. Which of them can be paid with one ATP under standard conditions? What is $\Delta G'^\circ$ of each sum?
2. A cell runs out of food, and its ATP falls while ADP and phosphate rise. What happens to the payment of one ATP, and why?
3. "ATP is split, and the energy that is set free goes to the sugar." Say it better in one sentence.
:::

::: figure fig:cou-check-atp {fig=p3-14-check-atp width=0.85}
For the questions. Three steps A, B and C that go up, and the step of ATP.
:::
