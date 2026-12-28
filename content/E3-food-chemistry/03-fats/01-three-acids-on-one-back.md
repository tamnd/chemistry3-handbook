---
title: Three Acids on One Back
---

Olive oil, butter, lard and the fat in a cocoa bean feel different in your hand and different on bread. Yet a chemist who has drawn one of them has almost drawn them all. They share one plan. Only the details of three chains change, and the details decide whether you need a bottle or a knife.

## One plan for all of them {#sec:snp-one-plan}

Start with glycerol. It is a small molecule with three carbon atoms and an OH group on each of them. Each OH group can become an ester with a fatty acid, and a water molecule leaves each time. With three acids you have a fat.

::: definition def:snp-triglyceride (Triglyceride) {lean="none: a definition"}
A **triglyceride** is a molecule in which the three OH groups of glycerol have become esters with three fatty acids. The three acids can be the same or different. Food fats and food oils consist almost entirely of triglycerides.
:::

::: figure fig:snp-one {fig=e3-03-one-triglyceride width=1}
A common molecule of cocoa butter. The shaded part comes from glycerol. Two chains come from stearic acid and are straight. The middle one comes from oleic acid. It has a *cis* double bond, and there it bends.
:::

You met such a molecule in @fig:drw-triolein, with three bent chains. In cocoa butter most molecules have a bent chain in the *middle* and straight ones on the two outer places [@wikipediacocoabutter2026]. Remember this. The whole story of the snap hangs on it.

The words need some care. A *fat* is solid in your kitchen and an *oil* is liquid there. This is a rule of the kitchen and not of chemistry, for the same coconut fat is firm in a cool room and pours on a summer day. In this chapter "fat" means both. A bottle of cooking oil has nothing to do with engine oil either, which is made of hydrocarbons and has no ester groups.

## Long, short, straight, bent {#sec:snp-long-short}

The glycerol part is the same in all fats. So the differences must come from the acids, and an acid can differ in two ways: in the length of its chain and in its double bonds.

::: figure fig:snp-bent {fig=e3-03-straight-and-bent width=1}
Three acids with 18 carbon atoms and their melting points [@wikipediastearicacid2026; @wikipediaelaidicacid2026; @wikipediaoleicacid2026]. The real bend of a *cis* chain is smaller than in this flat drawing, because the bonds beside the double bond can turn.
:::

Look at the second and the third acid. They have the same formula, $\ce{C18H34O2}$, and one double bond in the same place. The *trans* chain goes on straight, and the *cis* chain has a bend. That bend costs more than 30 degrees of melting point. Straight chains lie side by side over their full length, and each $\ce{CH2}$ group touches its neighbours. Each contact is weak, but there are many of them. A bent chain keeps its neighbours at a distance.

Length counts too. Palmitic acid has 16 carbon atoms and melts at 63 °C [@wikipediapalmiticacid2026]. Stearic acid has 18 and melts at 69 °C [@wikipediastearicacid2026]. Two more $\ce{CH2}$ groups mean more contacts.

Now six fats from a kitchen. A database gives the grams of each kind of acid in 100 g, and we have turned them into percent.

::: figure fig:snp-six {fig=e3-03-six-fats-as-bars width=1}
The fatty acids of six fats, sorted by their double bonds. Computed from FoodData Central [@usdafdc2025]. The words on the right say how you find the fat in a room at 20 °C.
:::

The rule works at the lower end. Fats with few straight chains are liquid. It fails at the upper end. Coconut fat has more straight chains than butter, tallow or lard, and still it melts at 24 °C [@wikipediacoconutoil2026], while a good piece of tallow stays firm. Why? A bar for the double bonds says nothing about the *length*. About half of the straight chains in coconut fat have only 12 carbon atoms [@wikipediacoconutoil2026]. Two rules pull in opposite directions here, and short chains win.

## How many different fats? {#sec:snp-how-many}

A fat has many molecules, and they need not be the same. With only two acids, S for stearic and O for oleic, there are already several ways to fill three places.

::: figure fig:snp-places {fig=e3-03-count-the-places width=1}
Two acids on three places. SSO read from the other end is OSS, and we count it as the same molecule. SOS and SSO have the same acids and are two different substances.
:::

::: example ex:snp-count (Counting fats)
*Question.* How many different triglycerides can three fatty acids make? And five?

*Plan.* Fill the middle place first. Then count the pairs for the two outer places. A pair and its mirror image count once.

*Work.* With $n$ acids there are $n$ ways to fill the middle. The outer places can hold two equal acids in $n$ ways, or two different ones in $n(n-1)/2$ ways. Together this is $n(n+1)/2$. So the number is
$$ N = n \times \frac{n(n+1)}{2} = \frac{n^2(n+1)}{2}. $$ {#eq:snp-count}
For three acids $N = 9 \times 4/2 = 18$. For five acids $N = 25 \times 6/2 = 75$.

*Check.* Two acids must give the six of @fig:snp-places, and $4 \times 3/2 = 6$.

*What it means.* The number grows almost as the cube of $n$. A fat with a handful of acids is a mixture of dozens of substances. We counted a molecule and its mirror image as one. They are not the same thing: a fat with two different acids outside is chiral [@wikipediatriglyceride2026]. If you count them as two, the number is $n^3$, so 27 and 125.
:::

Butter is the extreme case. More than 400 fatty acids have been found in milk fat, most of them in tiny amounts, and more than 200 triglycerides [@zampouni2026]. It melts over a range from about −40 °C to 40 °C. Cocoa butter is the other extreme. Three acids make up 95 percent of it, and three molecules make up most of the fat: POP, POS and SOS, where P stands for palmitic acid [@wikipediacocoabutter2026; @stobbs2025]. A plant in the tropics makes a fat that is nearly pure, and this is why it melts so sharply.

::: example ex:snp-iodine (One bend per molecule)
*Question.* Each double bond of a fat takes up one molecule of iodine, so chemists count double bonds with iodine (@ex:drw-iodine-number). For triolein, with three double bonds in a molecule, 100 g take up 86 g. For cocoa butter the books give 32 to 35 g [@wikipediacocoabutter2026]. How many double bonds has a molecule of cocoa butter on average?

*Plan.* Go from grams of iodine to moles, and divide by the moles of fat. One mole of iodine has 253.8 g. For the fat we take 866 g/mol, which we computed from its fatty acids.

*Work.* 100 g of fat are $100/866 = 0.1155$ mol. 32 g of iodine are $32/253.8 = 0.1261$ mol, and 35 g are 0.1379 mol. The quotients are $0.1261/0.1155 = 1.09$ and $0.1379/0.1155 = 1.19$.

*Check.* A molecule SOS has one double bond and 889.5 g/mol. It would take up $253.8/889.5 = 28.5$ g for 100 g. The measured value lies a little above, because a few molecules have more than one bend.

*What it means.* On average there is about one double bond in each molecule of cocoa butter. This fits @fig:snp-one. It does not prove it. One half of the molecules with no bend and the other half with two would give the same number.
:::

::: check chk:three-acids-on-one-back
1. @fig:snp-check-liquid shows the acids of three fats. All chains have 16 or 18 carbon atoms. Which one do you expect in a bottle?
2. Which has the higher melting point, stearic acid or elaidic acid? Both are straight. What else could play a part?
3. How many different triglycerides can four acids make?
4. Somebody says "coconut fat has the most saturated acids, so it must melt last". What has been left out?
:::

::: figure fig:snp-check-liquid {fig=e3-03-check-solid-or-liquid width=1}
For the check question 1. The acids of three fats in percent. Invented numbers.
:::
