---
title: One Name in Layers
---

Somebody went through web sites and looked up caffeine. At least six different lines came together [@inchifaq2026]. They were no slips of a tired person. Each line came from a program that writes one line for each molecule, whoever draws it. But the programs came from different makers, and each kept its promise in its own way.

You know the trouble since Section 12.1. Two people number the atoms of one molecule in two ways, and then their lists look different. How can they find out that they have the same molecule? One way is to compare the lists atom by atom until your eyes hurt. There is a better one. Let a rule choose one list out of all that are possible. If everybody uses the same rule, everybody gets the same list, and then a look is enough.

## A rule that picks one list {#sec:smi-pick}

Try it with ethanol and its six numberings. Our first rule is *carbon before oxygen*. Now the oxygen must be atom 3, and only two numberings are left. The second rule is *an atom with fewer neighbours goes first*. The carbon of the $\ce{CH3}$ group has one neighbour and the carbon in the middle has two. So the $\ce{CH3}$ group is atom 1, and the list of bonds is 1 and 2, 2 and 3. Nobody had a choice.

Two rules are enough for ethanol, and larger molecules need more. In aspirin many atoms are still equal after the first two, and a program must look at the neighbours of their neighbours. Volume F9 shows how this is done without a trial of all six billion numberings. Here it matters that the numbers come out of the structure. You do not choose them, and neither does the name. @fig:smi-who shows the difference for caffeine.

::: figure fig:smi-who {fig=f4-12-who-numbers-the-atoms width=1}
Caffeine with two sets of numbers. Left, the numbers of the ring in the name, 1,3,7-trimethylpurine-2,6-dione. Right, the numbers that the InChI program gives.
:::

In 2000 IUPAC and the standards institute of the United States, NIST, began to make such a rule for all of chemistry [@heller2015]. The result is the International Chemical Identifier. Its makers say *inchee* [@inchifaq2026].

::: definition def:smi-inchi (InChI) {lean="none: a code that a program makes, with rules that fill a manual"}
The **InChI** of a substance is a line of text that a program makes from its structure. The rules are the same for everybody, and the program is free. The line begins with `InChI=1S/`, for version 1 in its standard form. After that come layers with a slash between them, and each layer adds one kind of information.
:::

@fig:smi-one has the four lines of ethanol from Section 12.2. They go into the program, and one InChI comes out.

::: figure fig:smi-one {fig=f4-12-one-structure-one-inchi width=1}
Four ways to write ethanol, and one InChI.
:::

An InChI is made by a computer for a computer. You are not expected to write one. But you can read one, and it is a pleasure to see how little it needs.

## Read it layer by layer {#sec:smi-layers}

::: example ex:smi-inchi-ethanol (The three layers of ethanol)
The InChI of ethanol is `InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3`. @fig:smi-read takes it apart.

*The formula,* `C2H6O`. It also tells you how the atoms are numbered: all carbons first, then the other elements in the order of the formula. So atoms 1 and 2 are carbon and atom 3 is oxygen. Hydrogen gets no numbers.

*The bonds,* `c1-2-3`. The letter c stands for *connections*. Atom 1 is joined to atom 2, and atom 2 to atom 3.

*The hydrogens,* `h3H,2H2,1H3`. Atom 3 carries one hydrogen, atom 2 carries two, and atom 1 carries three.

Together: $\ce{CH3-CH2-OH}$.
:::

::: figure fig:smi-read {fig=f4-12-inchi-read-ethanol width=1}
Each layer of the InChI of ethanol says one thing about the drawing under it.
:::

Longer ones have a few more habits, and you know them already. Round brackets are a side trip, as in a SMILES. A number that comes a second time closes a ring, so benzene has `c1-2-4-6-5-3-1`. In the layer of the hydrogens, `1-3H3` means that each of the atoms 1 to 3 carries three.

There is also something that you may miss. Read acetic acid, `InChI=1S/C2H4O2/c1-2(3)4/h1H3,(H,3,4)`. Carbon 2 is joined to carbon 1 and to the two oxygens 3 and 4. Where is the double bond?

It is not there, and no InChI has a sign for one [@inchifaq2026]. You can find it by counting. Carbon 1 has three hydrogens and one neighbour, so it is full. Carbon 2 has three neighbours and no hydrogen. It needs a fourth bond, and only an oxygen can give it. The one hydrogen that is left sits on the other oxygen.

On which oxygen? The layer says `(H,3,4)`: one hydrogen for atoms 3 and 4 together. The two oxygens would be the same without it, and in water it goes from one to the other all the time. So the InChI does not choose.

## Each layer shuts something out {#sec:smi-narrow}

Now you can see what a layer is good for. Take the layers of L-alanine one after the other, and ask each time how many drawings still fit. @fig:smi-cake shows the count.

::: figure fig:smi-cake {fig=f4-12-layers-of-an-inchi width=1 interactive=layer-by-layer}
The InChI of L-alanine, `InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1`. With each layer fewer drawings fit, until one is left.
:::

With the formula $\ce{C3H7NO2}$ you can draw 391 different molecules, if each atom has its usual number of bonds. We counted them with a program. Many of them would not last a second in a bottle, but they are drawings with that formula. The bonds bring the number down to 4. The hydrogens leave one, alanine. It has a left and a right hand, so two substances still fit, and the last layers choose between them.

These last layers are short, `/t2-/m0/s1`. The first part says that atom 2 is a centre with a hand and gives it a mark, here a minus. D-alanine has the same mark. The two differ only in the next part, `/m0` for one mirror image and `/m1` for the other. The end, `/s1`, says that the hand is known.

A double bond gets its mark in a layer `/b`. The *E* form of but-2-ene has `/b4-3+`, and the *Z* form has `/b4-3-`.

::: pitfall
The marks `+` and `-`, and also `/m0` and `/m1`, come from the numbers that the program gave to the atoms. They are no other way to write R and S or *E* and *Z* [@heller2015]. L-alanine is S and has `/m0`. The amino acid L-cysteine has `/m0` too, and it is R.
:::

Some substances need layers that alanine does not have. This table has all that you will meet in this book.

| Layer | What it adds | Example |
|:---|:---|:---|
| no letter | the formula | `C2H6O` |
| `/c` | which atoms are joined | `c1-2-3` |
| `/h` | where the hydrogens are | `h3H,2H2,1H3` |
| `/q` | the charge of a part | `q;+1` in sodium acetate |
| `/p` | $\ce{H+}$ added or taken away | `p-1` in acetate |
| `/b` | the two sides of a double bond | `b4-3+` |
| `/t`, `/m`, `/s` | the hands | `t2-/m0/s1` |
| `/i` | other isotopes | `i2D2,3D` |

A layer is there only when it has something to say. If the source of a structure did not give a hand, there is no `/t`.

## What it lets go {#sec:smi-lets-go}

An InChI puts some drawings together on purpose. @fig:smi-tautomers has two of them. Left the hydrogen is on the oxygen, right it is on the nitrogen. In a solution it goes from one place to the other and back, and nobody can sell you only the left form. Both drawings have one InChI, and its layer of hydrogens says `(H,6,7)`: one hydrogen for atoms 6 and 7.

::: figure fig:smi-tautomers {fig=f4-12-tautomers-one-key width=1}
2-Hydroxypyridine and 2-pyridone. Two drawings and two SMILES, but one InChI.
:::

The program does this for the common cases, such as acids and rings like this one. It does not do it for each hydrogen that can move [@inchifaq2026].

It also cuts each bond to a metal. This helps with salts, because then it does not matter if somebody drew sodium acetate with a line between Na and O. In Section 12.6 you will see what it costs. And some things have no standard InChI at all: a plastic with chains of many lengths, or a molecule in one special fold [@inchifaq2026].

Can you go back from the InChI to the drawing? Yes, and a program can too. In a test with about 39 million structures, 99.95 percent came back as they were [@heller2015]. So an InChI describes a molecule as fully as a SMILES does. Its price is the length. That of L-alanine has 59 signs for six atoms, and you would not like to read it to anybody on the phone.

::: check chk:layers
1. The InChI of methane is `InChI=1S/CH4/h1H4`. Why does it have no layer `/c`?
2. Which molecule is `InChI=1S/C2H6O/c1-3-2/h1-2H3`?
3. In `InChI=1S/C3H6O/c1-3(2)4/h1-2H3` there is a double bond. Between which atoms? What is the substance?
4. Two InChIs are the same up to `/t2-`. Then one goes on with `/m0/s1` and the other with `/m1/s1`. What do you know about the two substances?
5. One supplier gives an InChI of menthol without the layers `/t`, `/m` and `/s`. What should you ask before you order?
:::
