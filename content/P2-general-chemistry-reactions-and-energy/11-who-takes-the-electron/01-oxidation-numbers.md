---
title: Counting electrons that you cannot see
---

Before the lamp, look at the same two metals with no wire at all. A teacher puts a strip of zinc into a blue solution of copper sulfate, in a tray and with gloves and glasses, because copper sulfate harms the eyes and water life and must not go down the sink. In a few minutes the grey strip turns dark, and a brown layer grows on it, as in @fig:ele-zinc-in-copper. The blue gets weaker. After some hours the liquid can be nearly clear, with brown crumbs on the floor of the beaker.

::: figure fig:ele-zinc-in-copper {fig=p2-11-zinc-in-copper width=1}
Zinc in a solution of copper sulfate. The brown coat is copper metal, and the blue fades because the copper ions leave the water. A drawing, not a photograph.
:::

The brown layer is copper. It came out of the water, where it was present as the blue ion $\ce{Cu^2+}$. Something went in for it: the strip gets thinner, and the clear liquid now holds $\ce{Zn^2+}$. The sulfate ions were there before and are there after. They only watch, so leave them out.

::: reaction rxn:ele-zinc-copper (Zinc in a solution of copper ions)
$$
\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}
$$
:::

Now read the charges and not the letters. A zinc atom has no charge, and as an ion it has two plus. It can get there in only one way: it leaves two electrons behind. A copper ion has two plus, and as an atom in the brown layer it has none, so it picked up two electrons. No atom changed into another atom. Two electrons changed their owner. @fig:ele-zinc-in-copper-particles shows the place where it happens, the face of the metal.

::: figure fig:ele-zinc-in-copper-particles {fig=p2-11-zinc-in-copper-particles width=1}
What happens at the face of the zinc. One zinc atom leaves its two electrons in the metal and goes into the water as an ion. A copper ion that touches the metal takes the two electrons and stays. The zinc and the copper need not be neighbours, because electrons move freely in a metal. The molecules of the water are not shown.
:::

::: example ex:ele-blue-fades (How many electrons is that?)
A beaker holds \qty{50.0}{mL} of a solution with \qty{0.100}{mol/L} of $\ce{Cu^2+}$. How many electrons change their owner until the blue is gone, and what does the strip weigh then?

There are $\qty{0.0500}{L} \times \qty{0.100}{mol/L} = \qty{5.00e-3}{mol}$ of copper ions. Each takes two electrons, so that is \qty{0.0100}{mol} of electrons, or $\qty{0.0100}{mol} \times \const[4]{N_A} = 6.02 \times 10^{21}$ of them.

The strip loses $\qty{5.00e-3}{mol} \times \qty{65.38}{g/mol} = \qty{0.327}{g}$ of zinc and gets $\qty{5.00e-3}{mol} \times \qty{63.546}{g/mol} = \qty{0.318}{g}$ of copper. If no crumb falls off, a kitchen scale shows no change at all: the difference is 9 mg.

Is that much charge? Each electron carries \const[4]{e}, so together they carry \qty{965}{C}. A lamp that needs \qty{10}{mA} would run on it for 27 hours. In the beaker all this charge crosses at the face of the zinc, and nobody gets any light from it. Keep that thought for @sec:the-cell.
:::

## When nobody has a charge {#sec:ele-shared-pairs}

With ions the counting was easy. Now a case without ions. When hydrogen burns in air, water forms, and the flame is hot. (Hydrogen mixed with air can explode, so this is not for home.)

$$ \ce{2H2(g) + O2(g) -> 2H2O(l)} $$

No ion is in this equation, neither before nor after. Did oxygen take electrons from hydrogen? In a water molecule each bond between O and H is a pair of electrons that both atoms share. So hydrogen has not lost its electron, and it has not kept it either. The pair is nearer to the oxygen atom, because oxygen has the larger electronegativity (volume P1, Chapter 8). By how much? That is a hard question, and the answer depends on how you cut the molecule into atoms.

Chemists escape with a rule of bookkeeping. They pretend. Give both electrons of a shared pair to the atom that pulls harder, the whole pair and not a part of it. Between two equal atoms split the pair, one electron for each. Then count what each atom has, and compare with a free atom. @fig:ele-who-gets-the-pair does this for three molecules.

::: figure fig:ele-who-gets-the-pair {fig=p2-11-who-gets-the-pair width=1}
Each dot is an outer electron. A circle holds the electrons that the rule gives to the atom. A free O atom has six outer electrons. In water the rule gives it eight, two more, so its number is −2. In hydrogen peroxide the pair between the two O atoms is split, and each O has seven.
:::

So the oxygen atom of water ends up with two electrons more than a free atom. It gets the number −2, because electrons are negative. Each hydrogen atom has lost its only electron and gets +1. The carbon atom of $\ce{CO2}$ lost all four of its outer electrons in this game: +4.

::: definition def:ele-oxidation-number (Oxidation number) {lean="none: a definition, with nothing to prove"}
The **oxidation number** of an atom is the charge that it would have if no pair of electrons were shared. Each shared pair goes to the atom with the larger electronegativity. Two equal atoms split their pair, one electron for each [@karen2016].
:::

We write the sign first, as +2 or −1. A real charge has the sign last, as in $\ce{Zn^2+}$. This small habit keeps apart what is counted and what is there.

## Four questions instead of a drawing {#sec:ele-rules}

You do not have to draw dots each time. The drawing always gives the same few results, and they fit into the four steps of @fig:ele-oxidation-rules. Take them in this order, and stop as soon as every atom has a number.

::: figure fig:ele-oxidation-rules {fig=p2-11-oxidation-rules width=1}
The rules in their order, with sulfuric acid as the example. In step 3 the earlier entry wins: F always has −1, then the metals of groups 1 and 2 have +1 and +2, then H has +1, then O has −2.
:::

The rules are not new laws. Oxygen has −2 because it pulls two pairs from its neighbours, and only fluorine pulls harder. The order in step 3 takes care of the exceptions. In $\ce{H2O2}$ the two hydrogen atoms come first with +1 each. The sum must be zero, so only −1 is left for each O, as in the drawing. In sodium hydride, $\ce{NaH}$, sodium comes first with +1, and H gets −1.

::: example ex:ele-oxidation-numbers (Three ions and one metal hydride)
What is the oxidation number of (a) N in $\ce{NO3-}$, (b) Mn in $\ce{MnO4-}$, (c) Cr in $\ce{Cr2O7^2-}$, (d) H in $\ce{CaH2}$?

The oxidation numbers of all atoms add up to the charge of the whole.

(a) Three O atoms make $3(-2) = -6$, and the whole has $-1$. So N has $-1 + 6 = +5$.

(b) Four O atoms make $-8$, and the whole has $-1$. So Mn has $-1 + 8 = +7$. Manganese has seven outer electrons, two in 4s and five in 3d. All of them are counted as gone, so no number can be higher.

(c) Seven O atoms make $-14$, and the whole has $-2$. The two Cr atoms have $-2 + 14 = +12$ together, so each has $+6$.

(d) Calcium is in group 2 and comes first with +2. The whole has no charge, so the two H atoms have $-2$ together, and each has $-1$. The rule "hydrogen has +1" fails for metals, because hydrogen pulls harder than they do.
:::

## Up, down, and the two old words {#sec:ele-up-and-down}

Now the hydrogen flame is as clear as the zinc strip. In $\ce{H2}$ and in $\ce{O2}$ each atom has 0. In water H has +1 and O has −2. The numbers of four H atoms went up by one each, and the numbers of two O atoms went down by two each: four up, four down. Electrons cannot vanish, so ups and downs are always equal.

A number that goes up means that the atom gave electrons away. This is [oxidation]{.idx}. A number that goes down means that it got electrons. This is [reduction]{.idx}. The first word comes from oxygen, the taker that everybody met first. The second fits the number: it is reduced. A reaction in which oxidation numbers change is a [redox reaction]{.idx}.

The two always come together, and this gives two more words. Zinc makes the copper ion lose its charge, so zinc is the [reducing agent]{.idx}, and in doing so it is itself oxidized. The copper ion is the [oxidizing agent]{.idx}, also called the oxidizer, and it is itself reduced. Readers often turn these around. A test helps: ask who has more electrons at the end. That one was the oxidizer.

One element can stand on many steps. @fig:ele-oxidation-map shows nitrogen, which can own up to eight outer electrons or none.

::: figure fig:ele-oxidation-map {fig=p2-11-oxidation-map width=1}
Nitrogen can have nine different oxidation numbers, one for each whole step from −3 to +5. In nitrous oxide the two N atoms are not alike, and +1 is their mean.
:::

Life depends on this ladder. The ammonium ion $\ce{NH4+}$ is on the same step as ammonia, −3. Plants take up nitrogen as $\ce{NH4+}$ or $\ce{NO3-}$, and the air offers $\ce{N2}$, in the middle. To get off the middle step costs a great deal of energy or a good catalyst.

Do all reactions move electrons? No. When a solution of table salt meets one of silver nitrate, white silver chloride falls out: $\ce{Ag+ + Cl- -> AgCl}$. Silver has +1 before and after, chlorine −1 before and after. Ions found each other, and no electron changed its owner. When you meet a new equation, this is the first thing to test, and it takes a minute.

## What the number is not {#sec:ele-not-a-charge}

The rule began with "pretend", and it is easy to forget this. Does the oxygen atom of water carry the charge of two electrons? You can ask the molecule. Water has a measured [dipole moment]{.idx}: one side is a little negative and the other a little positive. For a single molecule it is 1.855 debye [@cccbdb2022], where one debye is 0.2082 of an electron charge times one ångström.

Put a charge $+q$ on each hydrogen nucleus and $-2q$ on the oxygen nucleus. The bonds are 0.958 Å long with an angle of 104.5° between them [@cccbdb2022]. Along the line that halves the angle, the hydrogen nuclei are $0.958 \cos 52.2° = 0.587$ Å from the oxygen. So the dipole moment is $2q \times 0.587$ Å, and it must be $1.855 \times 0.2082 = 0.386$ electron charges times ångström. This gives $q = 0.33$, as in the right half of @fig:ele-not-a-charge.

::: figure fig:ele-not-a-charge {fig=p2-11-not-a-charge width=0.8}
One water molecule, two ways to count. Left: oxidation numbers, from the rule. Right: charges in units of the charge of a proton, computed from the measured dipole moment, with each charge put on a nucleus.
:::

So the oxygen atom carries about −0.66 and not −2. Even this number is a model, because real charge is a cloud and does not sit on nuclei. Other ways to cut the cloud give other numbers. The oxidation number is not one of them. It never asked where the charge is.

::: pitfall pit:ele-number-is-not-charge (The manganese atom with charge seven)
In $\ce{MnO4-}$ manganese has the oxidation number +7. No atom in that ion has a charge of seven protons. A charge like this would pull electrons out of everything around it. The number +7 says one thing only: count as if the oxygen atoms had taken all the shared pairs. Also, the number belongs to an atom and not to a group. The ion $\ce{SO4^2-}$ has the charge two minus, and it has no oxidation number. Its S has +6, and each O has −2.
:::

Why keep a number that is not real? Because its changes are honest. The rule cuts the molecules before and after in the same way, so what goes up in one place goes down in another, and the sum tells how many electrons the reaction moves. The value for one atom is a convention. The count for the whole reaction is what a wire can carry, and an ammeter can check it.

The rule has a weak spot too. When two atoms pull almost equally, a small difference decides about a whole pair. In such cases, for example with bonds between two different metals, the experts disagree on the numbers. The rules that the chemists' union published in 2016 name the typical cases [@karen2016].

::: check chk:oxidation-numbers
1. Give the oxidation number of S in $\ce{H2S}$, in $\ce{S8}$, in $\ce{SO2}$ and in $\ce{SO4^2-}$. In which of them can sulfur only lose electrons, and in which can it only gain them?
2. In the clock of Chapter 6, $\ce{H2O2 + 2I- + 2H+ -> I2 + 2H2O}$. Which atoms change their numbers? Who is the oxidizer?
3. A friend says: "In $\ce{CO2}$ the carbon atom is an ion with four plus." What is right in this, and what is wrong?
4. Limestone falls apart in a kiln: $\ce{CaCO3 -> CaO + CO2}$. Is this a redox reaction?
:::

You can now find who gives electrons and who takes them, and how many. In the beaker they went from hand to hand at one place. To put a lamp between the giver and the taker, you first have to write the two deeds down apart.
