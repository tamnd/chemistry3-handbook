---
title: Numbers That Find a Bottle
---

A bottle in a laboratory says 58-08-2. The web page of the shop that sold it says RYYVLZVUVIJVGH-UHFFFAOYSA-N. Both mean caffeine, and you can stare at them all day and find no nitrogen.

The codes of the last sections describe a molecule. These two point to it, as a telephone number points to a person. Nobody asks a telephone number for the colour of your eyes. You want it to be short, to belong to one person only, and to tell you when you have typed it wrong. How well do our two codes do that?

## A key of 27 signs {#sec:smi-key}

An InChI is good for programs and bad for a search on the web. In one collection of ten million substances the mean length was 146 signs, and search programs broke the line apart at each slash and comma [@inchifaq2026]. So since 2007 each InChI has had a short form.

::: definition def:smi-inchikey (InChIKey) {lean="none: a code made by a program from another code"}
The **InChIKey** is a short form of an InChI, made by a program. It always has 27 signs: 14 capital letters, a hyphen, 10 capital letters, a hyphen, and one more letter.
:::

@fig:smi-key shows what each part is made from. The first 14 letters come from the formula, the bonds and the hydrogens. The next eight come from everything else, such as hands, sides of double bonds and isotopes. Then S says that the InChI is a standard one, and A stands for version 1. The last letter counts $\ce{H+}$. It is N when none was added or taken away, M when one was taken away, and O when one was added.

::: figure fig:smi-key {fig=f4-12-key-anatomy width=1}
The key of L-alanine and its parts. Under it, the layers of the InChI from which each part is made.
:::

How can 14 letters hold any formula and any set of bonds? They do not hold it. The program stirs the text of the InChI until one number comes out that always has the same length, and it writes this number in letters. The same text always gives the same letters. A small change in the text gives letters that look nothing like the old ones. Ethanol begins with LFQSCWFLJHTTHZ, and propan-1-ol, with one more $\ce{CH2}$, begins with BDERNNFJNOPAEC.

There is no way back. You can make a key from an InChI, but no program can make the InChI from a key. It can only look the key up in a list, as you do with a telephone number. A finger leaves a fingerprint in the same way, and nobody can grow the finger from it.

::: example ex:smi-acetate (One letter for a proton)
Acetic acid has the key QTBSBXVTEAMEQO-UHFFFAOYSA-N. Its ion acetate has QTBSBXVTEAMEQO-UHFFFAOYSA-M.

*Compare.* The first 25 letters and hyphens agree, and only the last letter differs. M comes before N in the alphabet, and M means one $\ce{H+}$ less.

*Use it.* You look for data on acetic acid, and a table gives the key with M. The table is about the ion, so take care: numbers such as the molar mass and the solubility may belong to a salt.
:::

Many keys have the same middle, UHFFFAOYSA. In our table of sixty substances 49 have it. It is what comes out when the program has nothing to stir, because the layers for hands and isotopes are empty. So this middle is a message that you can read: *no hand was given*. @fig:smi-empty compares three keys of alanine.

::: figure fig:smi-empty {fig=f4-12-empty-layer width=1}
Alanine without a hand, L-alanine and D-alanine. The first parts agree. The middle of the first key says that the source gave no hand.
:::

## Two things that go wrong with keys {#sec:smi-chance}

Two different molecules could by accident get the same first part. How probable is it? The 14 letters hold 65 bits, so there are $2^{65} = 3.7 \times 10^{19}$ different ones. The 119 million compounds of PubChem form about $\frac{1}{2} \times (1.19 \times 10^{8})^2 = 7.1 \times 10^{15}$ pairs. So the number of pairs that you expect with the same first part is

$$\frac{7.1 \times 10^{15}}{3.7 \times 10^{19}} = 1.9 \times 10^{-4}$$

That is one accident in about 5000 collections of this size. The people who look after the program give a similar chance, a little above 0.01 percent for the whole collection [@goodman2021]. @fig:smi-collisions shows how much larger a collection must be before you have to worry.

::: figure fig:smi-collisions {fig=f4-12-collisions width=1}
How many pairs with the same first part to expect in a collection. Both scales go up by factors. The collection PubChem is the dot.
:::

Accidents are not the trouble, then. The trouble comes from what the InChI lets go, and from how somebody drew the substance.

::: example ex:smi-key-fails (Two twins of platinum, one key)
Chapter 4 had two substances with the formula $\ce{[PtCl2(NH3)2]}$. In cisplatin the two chlorides are neighbours, and in the *trans* form they are opposite (@fig:smi-twins). The first is a medicine, and the second is not.

*The keys.* The program cuts all bonds to platinum. What is left is a list of parts: two chlorides, two ammonias, one platinum. It is the same list for both forms, so both have the key LXZZYRPGZAFOLE-UHFFFAOYSA-L.

*The record.* PubChem files its data by structure. In one record you find the CAS numbers of both, 15663-27-1 for the *cis* form and 14913-33-8 for the *trans* form [@pubchem2026].

*What to do.* For a complex, do not trust the key by itself. Use the name with *cis* or *trans*, and the CAS number.
:::

::: figure fig:smi-twins {fig=f4-12-platinum-twins width=1}
Two substances with one key. The CAS numbers are different.
:::

The other way round it happens too. Iron(III) oxide, the red of rust and of old barns, has no molecules. Its crystal goes on and on, and each program needs some drawing. One person draws iron and oxygen with bonds between them, another draws ions with charges. @fig:smi-rust shows the two keys that come out, for one red powder.

::: figure fig:smi-rust {fig=f4-12-salt-with-two-keys width=1}
Two drawings of iron(III) oxide and their keys. The powder does not know which one was used.
:::

You can meet this with your own eyes. For the pigment Prussian blue, PubChem and Wikipedia give different keys (@fig:smi-prussian). One counts the cyanides as ions with a charge each, and the other puts the charges on the iron. The CAS number is the same on both pages.

::: figure fig:smi-prussian {fig=f4-12-prussian-blue-two-keys width=1}
One pigment on two web pages, both read in December 2026 [@pubchem2026; @wikipediaprussianblue2026].
:::

So when two keys agree, you may believe that the two drawings agree. When they differ, look at the drawings before you say that the substances differ.

## A number from a register {#sec:smi-cas}

The number on the bottle has another history. No program made it from a structure. Since 1965 a register in the United States, run by the American Chemical Society, has given a number to each substance that comes in [@wikipediacas2026]. The next substance gets the next number [@cas2026]. So two numbers that are neighbours tell you only that two substances came in one after the other. The register now holds more than 300 million of them [@cas2026].

::: definition def:smi-cas-number (CAS number) {lean="none: a number that a register gives"}
The **CAS number** of a substance is its number in the register of the Chemical Abstracts Service. It has three parts with hyphens between them: two to seven digits, two digits, and one check digit.
:::

A register has an advantage. It does not need a structure, so an alloy, a plastic or an enzyme can have a number as well. It also has a drawback. You cannot work the number out. You must look it up or ask.

The last digit is there to catch slips, and @fig:smi-parts shows how to count for it.

::: figure fig:smi-parts {fig=f4-12-cas-parts width=1}
The CAS number of caffeine. The check digit stands at the right end, and the places of the other digits are counted from there.
:::

::: example ex:smi-check-digit (Test the number of caffeine)
Is 58-08-2 a possible CAS number?

*Take off the check digit.* It is 2. The other digits are 5, 8, 0, 8.

*Count the places from the right.* Place 1 has the 8, place 2 the 0, place 3 the 8 and place 4 the 5.

*Multiply and add.* $1 \times 8 + 2 \times 0 + 3 \times 8 + 4 \times 5 = 52$.

*Compare.* The last digit of 52 is 2, and this is the check digit. The number is possible. @fig:smi-wheel does the same sum on a wheel with ten marks, where only the last digit counts.
:::

::: figure fig:smi-wheel {fig=f4-12-check-digit-wheel width=1 interactive=digit-tester}
The sum for 58-08-2 as steps on a wheel of ten. The last step ends at 2.
:::

Why multiply by the place at all? Without it 58-08-2 and 85-08-2 would have the same sum, and exchanging two digits is one of the slips that hands like to make.

::: derivation der:smi-check-digit (What the check digit catches) {lean="none: a count of remainders of ten, done by hand here"}
*One wrong digit.* Somebody writes a digit that is off by $d$, at place $n$. The sum changes by $n \times d$, and the slip stays hidden only if this is a multiple of ten. The difference $d$ lies between 1 and 9 in size.

- At the places 1, 3, 7 and 9, no such $d$ makes $n \times d$ a multiple of ten. Each wrong digit is caught.
- At the places 2, 4, 6 and 8, only a difference of 5 does it, up or down. One wrong digit of nine passes.
- At place 5, each even $d$ does it: 2, 4, 6 or 8. About four of nine pass.
- A wrong check digit is always caught.

*Two neighbours exchanged.* The digits $a$ at place $n + 1$ and $b$ at place $n$ change seats. Before, they gave $(n + 1) a + n b$, and now they give $(n + 1) b + n a$. The difference is $a - b$. It is less than ten in size and not zero, so each such slip is caught.

There is one gap. If the check digit itself changes seats with the digit at place 1, the slip passes when the two differ by 5.
:::

::: example ex:smi-caught (Sixty numbers and every slip)
How good is this in practice? We let a program make each possible slip in the sixty CAS numbers of the table `f4-names`.

*One wrong digit.* There are 3324 ways to write one digit wrong. The check digit finds 3036 of them, which is 91 percent.

*Two neighbours exchanged.* There are 278 ways to exchange two neighbours that are different. It finds 272. One of the six that pass is 69-72-7, salicylic acid, written as 69-77-2.

@fig:smi-errors shows at which places the slips get through.
:::

::: figure fig:smi-errors {fig=f4-12-which-errors-pass width=1}
All 3324 single wrong digits in sixty CAS numbers, by the place of the digit. The dark parts pass the test.
:::

## Which code for which job {#sec:smi-which}

You have four codes now, and none of them wins. @fig:smi-codes puts them side by side.

::: figure fig:smi-codes {fig=f4-12-four-codes width=1}
Four codes for caffeine and what each of them can do.
:::

A right number can also be on the wrong page. PubChem has a record of β-D-glucose, and the first CAS number in its list was 9001-37-0 when we read it [@pubchem2026]. Do the sum: 70, and the check digit is 0. It is a real CAS number. But it belongs to glucose oxidase, an enzyme that acts on glucose [@wikipediaglucoseoxidase2026]. The number of the sugar, 492-61-5, comes second in the list. @fig:smi-wrong shows how to find out: look the number up in a second place and compare the formula.

::: figure fig:smi-wrong {fig=f4-12-wrong-cas-in-a-record width=1}
The check digit is right and the substance is wrong. Only a look at a second source finds it.
:::

Codes are easy to confuse with the thing itself. @fig:smi-three-views puts them back in their place. The powder is in the jar. The molecule has 24 atoms. The drawing and the codes are marks on paper about it.

::: figure fig:smi-three-views {fig=f4-12-three-views-line width=1}
Caffeine as a powder, as a molecule and as codes.
:::

This is the habit that the whole section comes down to. Use one code to find the bottle and another kind of code to check it, as in @fig:smi-shelf. A code that points finds things fast. A code that describes tells you if you found the right thing.

::: figure fig:smi-shelf {fig=f4-12-from-line-to-shelf width=1}
From a drawing to a bottle, and the way back that checks it.
:::

::: check chk:codes
1. The key of L-lactic acid is JVTAAEKCZFNVCJ-REOHCLBHSA-N, and that of L-alanine is QNAYBMKLOCPYGJ-REOHCLBHSA-N. The middle parts agree. What does this tell you about the two substances?
2. Ammonia has the key QGZKDVFQNNGYKY-UHFFFAOYSA-N. What is the key of the ammonium ion?
3. Is 7732-18-5 a possible CAS number? Its substance comes out of your tap.
4. A label says 50-87-2 for aspirin. The right number is 50-78-2. Does the check digit find the slip?
5. Two shops give the same CAS number for a white powder, and different keys. Name a harmless reason.
:::
