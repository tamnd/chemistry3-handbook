---
title: The Cell Does Both
---

Back to the runner. His liver has two pieces of three carbon atoms and needs one of six, and his fat cells build a long chain from pieces of two. The first job is an aldol, and the second one is a Claisen. Both happen in water, at 37 °C and at pH 7, with no strong base in sight.

## Three and three make six {#sec:ald-aldolase}

::: figure fig:ald-aldolase {fig=o2-07-aldolase-cut width=1}
Fructose 1,6-bisphosphate in its open form, and its two halves. The cut goes between C3 and C4, the alpha and the beta carbon of the C=O at C2. P stands for a phosphate group.
:::

Here is the molecule with six carbon atoms, *fructose 1,6-bisphosphate* (@fig:ald-aldolase). It looks full of oxygen, but you know how to read it. Find the C=O: it is C2. Count: C3 is alpha, and C4 is beta and has an OH. So this sugar is an aldol, and you know where to cut.

The alpha side has C1, C2 and C3. It is *dihydroxyacetone phosphate*, a ketone, and it is the giver. The beta side has C4, C5 and C6. It is *glyceraldehyde 3-phosphate*, an aldehyde, and it is the taker. An aldehyde takes better than a ketone, as always.

The enzyme that does this is called *aldolase*. It works both ways, as every catalyst does. When muscle burns sugar, it cuts, and this is a retro-aldol. When the liver builds sugar from the pieces, it joins [@wikipediaaldolase2026]. So the runner's lactate goes home as glucose, after a few more steps on each side of this one. This round trip between muscle and liver is called the Cori cycle.

## A lysine in place of the base {#sec:ald-enamine}

How does a cell make an enolate at pH 7? For a ketone with a number near 19 there is hardly any (@sec:alp-hydroxide). The aldolase of our muscles goes round the problem. It does not make the enolate at all (@fig:ald-enamine).

::: figure fig:ald-enamine {fig=o2-07-enamine-in-the-enzyme width=1}
The way in the pocket, in five frames. The amine of a lysine makes an iminium ion with the ketone. A proton leaves the alpha carbon, and an enamine is there. Its pair attacks the aldehyde. At the end water sets the lysine free.
:::

1. *The lysine adds, and water leaves.* The $\ce{NH2}$ of a lysine meets the C=O of the ketone, and an imine forms with a proton on its nitrogen atom (@def:imi-imine).
2. *Move H.* The $\ce{N+}$ pulls much harder than the oxygen atom did. A group of the enzyme takes the alpha proton easily, and an *enamine* is left (@sec:imi-two-places).
3. *Move E.* The enamine is the twin of the enolate, with nitrogen in the place of $\ce{O-}$. Its pair reaches the C=O carbon of the aldehyde. The new bond, C3 to C4, is there.
4. *Proton traffic.*
5. *Water comes in* and takes the place of the lysine (@sec:imi-back). The sugar goes, and the lysine waits for the next ketone.

Other living things, such as many bacteria and fungi, have an aldolase with a metal ion in its pocket, often zinc. It holds the oxygen atom of the C=O and pulls at it, and so the enolate gets a plus charge as its neighbour [@wikipediaaldolase2026]. These are two solutions to one problem: make the alpha hydrogen a better acid.

::: figure fig:ald-aldolase-turn {fig=o2-07-aldolase-turn width=1 interactive=aldolase-turn}
The lysine and the ketone in the pocket of aldolase from rabbit muscle, caught in a crystal as an imine. Turn it, and find the alpha carbon that will attack. Drawn from the entry 2QUU of the Protein Data Bank.
:::

This is no story made up at a desk. With one amino acid of the pocket exchanged, the enzyme was caught half way, and a crystal of it shows the bond between nitrogen and carbon [@stjean2007] (@fig:ald-aldolase-turn).

And one more difference. In a flask an aldol like this one makes several forms in space. In the pocket the aldehyde can come from one side only, and one form is made (@fig:ald-flask-pocket).

::: figure fig:ald-flask-pocket {fig=o2-07-flask-and-pocket width=1}
The same three questions put to the flask and to the pocket: who makes the partner rich, who chooses the giver, and how many forms come out.
:::

## Two at a time {#sec:ald-malonyl}

Now the fat. Its chain is built from acetyl groups that hang on sulfur, as thioesters (@sec:acy-sulfur). Two of them could make a Claisen: one gives, the other takes, and a thiolate leaves. An enzyme can do this. But the balance is bad. For two molecules of acetyl coenzyme A the constant is $1.1 \times 10^{-5}$ [@vogeli2018], and there is no strong base in a cell to pull with a last proton.

So the cell pays before the reaction. It hangs a $\ce{CO2}$ on the giver, at the alpha carbon, and spends one ATP on it. This giver is a *malonyl* thioester. When it meets its partner, the $\ce{CO2}$ goes out again, and it leaves its pair behind (@fig:ald-malonyl).

::: figure fig:ald-malonyl {fig=o2-07-malonyl-round width=1}
One joining step of the fat factory. Carbon dioxide leaves the giver, and the pair that stays attacks the C=O of the growing chain. The sulfur group of the chain leaves. The chain is longer by two carbon atoms.
:::

::: definition def:ald-decarboxylation (Decarboxylation) {lean="none: a definition, with nothing to prove"}
A **decarboxylation** is a reaction in which a molecule loses $\ce{CO2}$ from a carboxyl group, and an H atom or a new partner takes the place that is left.
:::

You saw one in @sec:alp-co2-out, where a proton came to the empty place. Here a C=O comes. The word of the step is "E, L", with a star on the E: the enolate does not come from a base that took a proton. It comes from the loss of $\ce{CO2}$.

After the joining the new C=O is still in the chain, and fat has none there. Three more steps take it out: a hydride comes as in Chapter 4, water leaves, and a second hydride comes. Look at the middle one. The OH sits at beta, next to an alpha hydrogen, beside a C=O. It is the loss of water from the aldol once more (@sec:ald-why-oh-leaves).

## Sixteen, and hardly ever fifteen {#sec:ald-sixteen}

::: figure fig:ald-fat-grows {fig=o2-07-fat-grows-by-two width=1 interactive=fat-round-counter}
A chain grows in the fat factory. Each round adds two carbon atoms and loses one molecule of carbon dioxide. Press for the next round, and count.
:::

The first piece is an acetyl group with two carbon atoms. Each round brings a giver with three and loses one of them as $\ce{CO2}$. So after $n$ rounds the chain has
$$ N = 2 + 2n $$ {#eq:ald-chain}
carbon atoms. Now you know why the fats of your kitchen have 16 or 18 carbon atoms in their chains, and hardly ever 15 or 17.

::: example ex:ald-sixteen
**How many rounds?** *Palmitic acid has 16 carbon atoms. How many rounds does it need, how many molecules of $\ce{CO2}$ go out, and how many acetyl groups go in?*

*Solution.* From @eq:ald-chain, $16 = 2 + 2n$, so $n = 7$. There are seven rounds and seven molecules of $\ce{CO2}$. One acetyl group is the start, and each giver was made from one more, so eight go in.

*Check.* $8 \times 2 = 16$. All carbon atoms of the acid come from acetyl groups. The $\ce{CO2}$ that goes out is the same one that was hung on, so it does not count.
:::

::: figure fig:ald-price {fig=o2-07-co2-as-the-price width=1}
The price of a joining step. Two acetyl groups together would have to climb by \qty{28}{kJ/mol}. With a malonyl group the same bond lies \qty{4}{kJ/mol} down. The ATP that hung the carbon dioxide on has paid the difference.
:::

Look at the two numbers in @fig:ald-price. The first follows from the constant above: $-RT\ln(1.1 \times 10^{-5}) = \qty{28}{kJ/mol}$. The second is an estimate for the step with a malonyl group, about \qty{-4}{kJ/mol} [@tippmann2017]. A gas that leaves the cell is a good way to make a step go forward.

The flask pulls its Claisen with a proton *after* the bond is made. The cell pushes with a $\ce{CO2}$ *before*. In both the new carbon bond does not pay for itself, and somebody has to know where the money comes from.

::: figure fig:ald-check-moves {fig=o2-07-check-find-the-moves width=1}
Three steps from living cells for @chk:ald-find. The groups of the enzymes are left out.
:::

::: check chk:ald-find
1. Find in each step of @fig:ald-check-moves the giver, the taker and the leaving group, if there is one.
2. Which of the three is an aldol, which is a Claisen, and which is a cut?
3. In fructose 1,6-bisphosphate, which carbon atoms come from the ketone? Give their numbers.
4. A chain begins with an acetyl group and goes through five rounds. How many carbon atoms does it have?
5. Why does the enzyme not simply take a proton from the acetyl thioester? Use an acid number of ethanol or water and the word "share" in your answer.
:::
