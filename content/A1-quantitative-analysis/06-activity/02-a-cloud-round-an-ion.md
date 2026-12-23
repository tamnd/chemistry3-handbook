---
title: A Cloud round an Ion
---

Most drawings of a salt solution show one ion with water round it. That is a good picture for the first moment. But put your finger on one sodium ion in 0.1 mol/L of table salt and look farther out than the water. The ions there stand about two nanometres apart, seven water molecules in a row. And round your finger there are not as many plus ions as minus ions.

## A mean and not a shell {#sec:act-cloud}

Two things act on the ions. Their charges sort them: a chloride ion near a sodium ion has less energy than far away, and another sodium ion has more. And the heat mixes them again, all the time. If the charges won, you would have a crystal. If the heat won, each kind would be everywhere in equal numbers. In a solution neither of them wins. Take the place at 0.5 nm from a sodium ion in 0.1 mol/L of table salt. The simple theory of the crowd says that you find a chloride ion there 2.3 times more often than by chance, and another sodium ion only 0.4 times as often. At 2 nm each kind is within 5 percent of chance (@fig:act-cloud).

::: figure fig:act-cloud {fig=a1-06-cloud-round-one-ion width=1}
Left: the mean of many thousand moments round one plus ion, as shades of the surplus of minus. Right: the same as two curves for 0.1 mol/L of salt with single charges. A value of 1 means "as often as by chance". Computed with the simplest theory, for ions without a size.
:::

::: definition def:act-ionic-atmosphere (Ionic atmosphere) {lean="none: a definition of a mean, with nothing to prove"}
The **ionic atmosphere** of an ion is the mean surplus of the opposite charge around it. Added up over all distances, it is exactly as large as the charge of the ion, with the other sign.
:::

The word "mean" is the hard part of this definition. Look at one moment, and there is often nothing to see. A ball of 1 nm round the sodium ion holds half an ion on the average. So in most moments it is empty. Sometimes a chloride ion passes through, less often a sodium ion. @fig:act-film shows ten such moments, and beside them 200 moments laid over each other. In one of the ten the plus ions round the middle even have a large majority. The surplus of minus shows only in the sum. No minus ion belongs to this plus ion, and none stays. @fig:act-space shows one more moment, now in space.

::: figure fig:act-film {fig=a1-06-film-and-mean width=1}
Ten moments round one plus ion, drawn by a computer with the chances of the simple theory. At the right 200 such moments are laid over each other: they hold 447 minus ions and 346 plus ions. The circle has a radius of 2 nm. Simulated.
:::

::: figure fig:act-space {fig=a1-06-cloud-in-space interactive=cloud-in-space width=1}
One moment in space, for 0.1 mol/L of salt: one plus ion with its 61 nearest neighbours, 31 minus and 30 plus, seen from two sides. The inner ball has a radius of 2 nm. Simulated with the chances of the simple theory.
:::

Compare the two sides in @fig:act-space. From each side the plus ion seems to have another nearest neighbour. Then count inside the inner ball: three minus ions and two plus ions. In the web edition you turn the picture and make the inner ball larger. At 3 nm you count 6 and 4, at 4 nm 19 and 16, and at 5 nm 31 and 30. In this one moment the surplus goes up and down with the distance. Only in the mean does it grow smoothly to one whole charge.

## How far does the cloud reach? {#sec:act-size}

If you put in more salt, there are more ions to choose from, so the charge in the middle is balanced within a shorter distance. The cloud gets narrower, and it does not get weaker. The theory gives one number for its thickness. Cut the cloud into thin shells like an onion: the shell at this distance holds more of the surplus than any other. About a quarter of the surplus lies inside it, and the rest outside.

$$ \text{thickness} = \frac{\qty{0.304}{nm}}{\sqrt{I/(\qty{1}{mol/L})}} \qquad \text{(water, 25 °C)}. $$ {#eq:act-thickness}
We say in a moment what $I$ is. For table salt it is the concentration. At 0.001 mol/L the cloud is 9.6 nm thick, more than 30 water molecules in a row. At 0.1 mol/L it is 0.96 nm, and at 1 mol/L 0.30 nm, one single water molecule (@fig:act-size). That last number is a warning. A cloud as thin as a molecule is no cloud any more, and a theory that speaks of one will not hold there. In @fig:act-crowd you see two of these clouds with their ions.

::: figure fig:act-size {fig=a1-06-size-of-the-cloud width=0.98}
The thickness of the cloud against the ionic strength, and some things of the same size. Computed.
:::

::: figure fig:act-crowd {fig=a1-06-no-salt-much-salt interactive=crowd-slider width=1}
The same ion in 0.01 and in 0.1 mol/L of salt with single charges. The dashed ring marks the thickness of the cloud. The surplus inside is drawn by the chances of the simple theory. Simulated.
:::

In the web edition you move the salt of @fig:act-crowd from 0.001 up to 0.5 mol/L. The ring shrinks, and the ion in the middle has its surplus nearer. Before you let go, say where the ring will be when the salt is four times as much.

## A number for the crowd {#sec:act-strength}

How do you count a crowd in which some ions carry two charges? A calcium ion does two things twice. It is pulled twice as strongly by each charge that it meets, so it is found in a cloud with twice the surplus. And when it is there, it brings two charges. Two times two makes four (@fig:act-squared).

::: figure fig:act-squared {fig=a1-06-charges-count-squared width=1}
Why the charges count squared. An ion with $z$ charges comes $z$ times as eagerly and brings $z$ charges, so it counts as $z^2$ tiles.
:::

Gilbert Lewis and Merle Randall had the number before anybody had the theory. In 1921 they saw that the salts fall into line when one uses this sum [@wikipediaionicstrength2026]:

::: definition def:act-ionic-strength (Ionic strength) {lean="none: a definition, with nothing to prove"}
The **ionic strength** $I$ of a solution is half of the sum over all kinds of ions, each with its concentration $c_i$ times the square of its charge $z_i$:
$$ I = \tfrac12 \sum_i c_i z_i^2 . $$ {#eq:act-strength}
:::

The half is there because each charge would be counted twice otherwise, once in the plus ions and once in the minus ions. With it, the ionic strength of table salt is its concentration.

::: example ex:act-ionic-strength (Three salts, the same concentration)
Each solution has 0.10 mol/L of a salt.

1. Sodium chloride: 0.10 of $\ce{Na+}$ and 0.10 of $\ce{Cl-}$. So $I = \tfrac12(0.10 \times 1 + 0.10 \times 1) = 0.10$ mol/L.
2. Calcium chloride: 0.10 of $\ce{Ca^2+}$ and 0.20 of $\ce{Cl-}$. So $I = \tfrac12(0.10 \times 4 + 0.20 \times 1) = 0.30$ mol/L.
3. Magnesium sulfate: 0.10 of $\ce{Mg^2+}$ and 0.10 of $\ce{SO4^2-}$. So $I = \tfrac12(0.10 \times 4 + 0.10 \times 4) = 0.40$ mol/L.

**Check.** The magnesium sulfate has fewer ions than the calcium chloride and still the larger strength. The charges do it. (In the real solution some magnesium and sulfate ions swim as a pair, which has no charge. So the true strength is lower than 0.40.)
:::

Now the sea. Volume P2 has the list of its ions, in mol for each kilogram of water. Sodium has 0.486, chloride 0.566 and potassium 0.0106. Magnesium has 0.0547, sulfate 0.0293 and calcium 0.0107 [@ioc2010]. The others are small. The ions with one charge give $\tfrac12(0.486 + 0.566 + 0.0106) = 0.531$. The ions with two charges give $\tfrac12 \times 4 \times (0.0547 + 0.0293 + 0.0107) = 0.189$. Together this is 0.72 mol/kg. Fewer than one ion in ten has two charges, and these few make a quarter of the strength.

@fig:act-bars puts the sea in a row with other waters. From the Amazon to a full brine there is a factor of ten thousand. And blood? The salt solution in a hospital bag is made so that the cells of the blood neither swell nor shrink in it. It has 0.154 mol/L of sodium chloride [@dailymed2024]. So your blood is a salt solution of about 0.15 mol/L, and not one of its acids has the constant from the table for pure water.

::: figure fig:act-bars {fig=a1-06-ionic-strength-bars width=0.98}
The ionic strength of five waters, on an axis on which each step is a factor of ten. Computed from their lists of ions. Data: [@hem1985] for the rivers, [@dailymed2024], [@ioc2010], [@hamer1972].
:::

::: check chk:act-compute-strength
1. Put the four solutions of @fig:act-check-strength in order, from the smallest ionic strength to the largest. Try it first without a calculator.
2. Sugar is dissolved in table salt solution, 0.5 mol/L. What does it do to the ionic strength?
3. You dilute a solution to a quarter. By what factor does the thickness of the cloud change?
4. The solution of the first page has 1 mmol/L of $\ce{KH2PO4}$ and 1 mmol/L of $\ce{Na2HPO4}$. Show that its ionic strength is 4 mmol/L before the table salt comes.
:::

::: figure fig:act-check-strength {fig=a1-06-check-compute-strength width=1}
For question 1. Four solutions of one litre, each with the amounts of its ions.
:::
