---
title: Inside Out
---

A strong wind gets under an umbrella. The ribs go flat, and then they stand up on the other side. The umbrella has the same parts as before, but it is turned inside out. Could a molecule do this?

Look at @fig:sub-three-panels. It shows one SN2 act in three ways. The substance is bromomethane, a poisonous gas [@epa2026methylbromide], and only trained people work with it. The numbers 1, 2 and 3 are the same moments in all three rows.

::: figure fig:sub-three-panels {fig=o1-08-three-panels-sn2 width=1}
A hydroxide ion and bromomethane: the arrows, the energy and the view in space. For the same bromide with the ethoxide ion, a close relative of hydroxide, the hill is 84 kJ/mol high [@dostrovsky1946]. The height of the right end is drawn by eye. In the lowest row only the oxygen atom of the hydroxide ion is drawn.
:::

In moment 1 three hydrogen atoms lean away from the bromine atom, to the left. In moment 3 they lean away from the oxygen atom, to the right. Between the two there is a moment when they stand upright, all in one plane with the carbon atom. This is moment 2, on top of the hill. The new bond is half made and the old one is half broken. You cannot put moment 2 into a bottle. It is a transition state, and it lasts no longer than one swing of a bond.

Move the partner in @fig:sub-umbrella by hand. Watch the three bonds that nobody touches.

::: figure fig:sub-umbrella {fig=o1-08-umbrella-turns width=1 interactive=umbrella-turns}
The three other bonds fold over while the oxygen atom comes nearer. The places between the start and the end are computed with a simple rule, and not measured.
:::

::: definition def:sub-walden-inversion {lean="none: a definition, with nothing to prove"}
**Walden inversion.** A **Walden inversion** is an exchange at a carbon atom in which the three bonds that stay fold over to the other side. The nucleophile comes from the side away from the leaving group.
:::

The name recalls Paul Walden. In 1896 he reported that one hand of a substance can be changed into the other hand and back [@walden1896]. At that time nobody could say in which step the turn happens.

## Behind or in front? {#sec:sub-turn}

The picture is nice, but why should you believe it? The nucleophile could also come from the front and push its way in beside the leaving group. Then the three other bonds would stay where they are. In the drawings of students you find both ways. You need an experiment that can tell them apart.

With bromomethane it is hopeless, because the umbrella with three equal ribs looks the same from both sides. You need a carbon atom with four different groups, so that the molecule has a hand. In 2-iodooctane the second carbon atom has a hydrogen atom, a short group, a long group and iodine. @fig:sub-odd-and-even shows what happens to one such molecule when each act turns it.

::: figure fig:sub-odd-and-even {fig=o1-08-odd-and-even width=1}
One molecule with one, two and three acts of exchange, if each act turns it inside out. The iodine atom has another colour after each act, because it is another atom.
:::

After one act the molecule has the other hand. After two acts it is back, though its iodine is now the third one. After an odd number of acts it is turned, and after an even number it is not. In a flask, some molecules have had no act yet, some one, and some two or three. So the hands get mixed, and the turn of the light fades. If the nucleophile came from the front, no molecule would ever change its hand, and the turn would stay for ever.

So the light fades in the first case and not in the second one. In the flask it fades. Is the question answered? Not yet. There is a third idea. Perhaps the iodide comes from either side, half and half. The light would fade in this case too. We must ask how *fast* it fades, and we must compare it with the number of acts. This is why the chemists needed two clocks.

## Two clocks {#sec:sub-two-clocks}

Who did this work, and how? @fig:sub-five-people shows the five chemists in their two groups.

::: figure fig:sub-five-people {fig=o1-08-five-people-1935 width=1}
How the work was shared, and why the first clock was a hurry. After 24 minutes half of the radioactive iodine is gone, and after 72 minutes one eighth is left.
:::

The paper has five names [@hughes1935]. Three of the authors, Juliusburger, Topley and Weiss, counted the exchange with radioactive iodine. Two of them, Hughes and Masterman, watched the light. The first group had no time to lose. Their iodine had a half-life of 24 minutes, and in this time they had to let the reaction run, stop it, separate the molecules from the ions, and count both.

This is a story of a laboratory of 1935 and not an experiment to repeat. Work with radioactive substances belongs to trained people in special rooms.

@fig:sub-table-1935 has the numbers of both groups, brought to the same amounts: 0.1377 mol/L of 2-iodooctane and 0.160 mol/L of iodide at 30.0 °C.

::: figure fig:sub-table-1935 {fig=o1-08-table-of-1935 width=1}
The numbers of the paper, in $10^{-5}$ mol in each litre and each second. The second clock is written as in the paper, where one unit is a pair of two hands. Each pair is two molecules that no longer turn the light.
:::

The mean of the first clock is 3.00, with an error of 0.25. The mean of the second clock is 2.88, with an error of 0.03. The two agree. Or do they? Here you must be careful, for the two numbers count different things. The second one counts *pairs*. In each pair there are two molecules, a turned one and one that is not turned, and their effects on the light cancel. So the number of molecules that are lost for the light is two times 2.88.

Why does one turned molecule take two out of the game? @fig:sub-cancel shows it with ten molecules.

::: figure fig:sub-cancel {fig=o1-08-cancel-in-pairs width=1}
Ten molecules of one hand turn the light by ten units. One of them is turned over. Now nine pull to the right and one pulls to the left, and eight units are left. One act has cost two units.
:::

That is the heart of the matter. Now we do it for a whole flask, where the acts hit the molecules by chance.

::: derivation der:sub-factor-two (One act costs two)
At the start all molecules have the same hand. At some later moment, let $N_1$ be the number of molecules with this first hand, and $N_2$ the number of turned ones. The turn of the light goes with the difference $N_1 - N_2$.

Wait for a short time, in which a small part $q$ of all molecules has an act. Each act turns its molecule. The first hand loses $q N_1$ molecules and gets $q N_2$ back. The turned hand loses $q N_2$ and gets $q N_1$. So the difference changes from $N_1 - N_2$ to
$$ (N_1 - q N_1 + q N_2) - (N_2 - q N_2 + q N_1) = (1 - 2q)\,(N_1 - N_2). $$
The difference falls by the part $2q$, when only the part $q$ of the molecules had an act. This is the factor two.

Now repeat this in $n$ small steps, until each molecule has had $x$ acts, counted as a mean. Then $q$ is $x$ divided by $n$, and the difference is multiplied by $(1 - 2x/n)^n$. With smaller and smaller steps this number goes to $\mathrm{e}^{-2x}$, as F1 shows for the exponential function. So the part of the rotation that is left is
$$ \frac{\alpha}{\alpha_0} = \mathrm{e}^{-2x}. $$ {#eq:sub-turned}
Suppose now that only half of the acts turn a molecule. Then $q$ becomes $q/2$, and
$$ \frac{\alpha}{\alpha_0} = \mathrm{e}^{-x}. $$ {#eq:sub-half-turned}
And if no act turns the molecule, nothing changes, and the part that is left is 1.
:::

::: lean der:sub-factor-two
**A computer checked this.** Lean checked @eq:sub-turned and @eq:sub-half-turned as two cases of one rule. If each act turns the molecule with the chance $p$, the part of the rotation that is left is $\mathrm{e}^{-2px}$. Lean found the same number in a second way, without small steps: chance decides how many acts each molecule has, with $x$ as the mean. Each act may hit any molecule equally often. This went in as it is.
:::

So the three ideas give three different answers. If each act turns the molecule, the second clock runs *two* times as fast as the first one. If the acts give half and half, both clocks run equally fast. If all acts come from the front, the second clock stands still.

::: example ex:sub-two-clocks
**What do the clocks say?** *Compute the ratio of the two clocks from the means 3.00 ± 0.25 and 2.88 ± 0.03, and decide among the three ideas.*

*Solution.* The first clock counts $3.00$ acts. The second clock counts $2 \times 2.88 = 5.76$ molecules that are lost for the light. The ratio is $5.76/3.00 = 1.92$.

The error of the first clock is $0.25/3.00 = 8.3$ %, and that of the second one is 1 %. Together they give 8.4 % of 1.92, and this is 0.16. So the ratio is $1.92 \pm 0.16$.

The value 2 is inside this range. The value 1 is $0.92/0.16$, so almost 6 errors away, and 0 is much farther. Each act turns the molecule.

*Check.* Use another way. By @eq:sub-turned the half-life of the rotation comes at $2x = 0.693$, so at $x = 0.35$. A flask of the second clock had 0.182 mol/L of iodide and only 0.0764 mol/L of 2-iodooctane. There the rotation has fallen to one half after 1484 s. The rate of the first clock, $3.00 \times 10^{-5}$, divided by the two concentrations 0.1377 and 0.160 mol/L, gives a constant $k_2$ of 0.00136 L/(mol s). So in 1484 s each molecule has had $x = 1.36 \times 10^{-3} \times 0.182 \times 1484 = 0.37$ acts. This is close to 0.35. The two flasks had different amounts of both partners, and one constant fits both. So @eq:sub-second-order holds for 2-iodooctane too.
:::

@fig:sub-three-ideas puts all of this into one graph.

::: figure fig:sub-three-ideas {fig=o1-08-three-ideas-three-curves width=1}
Three ideas, three curves, and nine angles from one run of 1935. The acts for each molecule come from the first clock, and the angles from the second one. No number was fitted.
:::

The nine points follow the lowest curve. The two others miss them by far. This is a strong test: two teams, two instruments, and one number that must come out as 2.

::: example ex:sub-half-act
**Half an act.** *After 0.5 acts for each molecule, how much of the rotation is left if each act turns the molecule? How much if the acts give half and half?*

*Solution.* In the first case it is $\mathrm{e}^{-2 \times 0.5} = \mathrm{e}^{-1} = 0.37$, so 37 %. In the second case it is $\mathrm{e}^{-0.5} = 0.61$, so 61 %.

*Check.* A row of 100 coins with heads up gets 50 acts, and each act picks a coin by chance and turns it. If no coin were picked two times, 50 would show heads and 50 tails, and nothing would be left. But some coins are picked two times and turn back. So something is left, and 37 % is possible.
:::

You can try both rules in @fig:sub-clocks-run. Let the acts happen one after the other, and watch the two bars.

::: figure fig:sub-clocks-run {fig=o1-08-two-clocks-run width=1 interactive=two-clocks-run}
Sixty simulated molecules after 30 acts. Only 24 of them have a new iodine, for some were hit two times or more. The iodine is the small ball. It stands on the right of a molecule with the first hand (blue) and on the left of a turned one (red). A filled iodine is a new one. The acts are chosen by chance with a fixed start of the random numbers.
:::

## What the clocks do not show {#sec:sub-not-shown}

The clocks say that each act turns the centre. They do not show a picture of the moment itself. The drawing with three partners in one line comes from other work. One reason for it lies in the clouds of @fig:sub-full-cloud.

::: figure fig:sub-full-cloud {fig=o1-08-full-cloud-behind width=1}
The full cloud of the nucleophile and the empty cloud of the C-Br bond. The empty cloud has its larger lobe behind the carbon atom. The shapes are drawn by hand from the model of P1, Chapter 12.
:::

A bond has a full cloud and also an empty one, which no electrons use. In the figure, the empty cloud of the bond between carbon and bromine has a dashed edge. When a pair goes into this empty cloud, the old bond gets weak and breaks. The cloud has its large lobe *behind* the carbon atom, and there the pair of the nucleophile can reach it best. In front, the leaving group is in the way, and its own pairs push the newcomer off. Computed energies for many such reactions agree with this [@hamlin2018].

So you have two kinds of support. The measurement says that the centre turns. The model says why. Keep them apart in your mind, for a model can be changed and the numbers of 1935 stay.

::: check chk:sub-turning
1. In the runs of 1935 the second clock gave 2.88 pairs in the time in which the first one gave 3.00 acts. Why is the ratio of the clocks 1.92 and not 0.96?
2. Which of the three curves in @fig:sub-check-front belongs to attack from the front? What would the two clocks have shown in that case?
3. A molecule of 2-iodooctane has had four acts of exchange, and each one turned it. Which hand has it now, and is its iodine atom the first one?
4. How many acts for each molecule are needed until 10 % of the rotation is left? Use $\ln 0.10 = -2.30$.
5. Bromomethane has an SN2 reaction with radioactive bromide. Why does the second clock not work here?
:::

::: figure fig:sub-check-front {fig=o1-08-check-what-if-front width=1}
Three curves for check question 2.
:::
