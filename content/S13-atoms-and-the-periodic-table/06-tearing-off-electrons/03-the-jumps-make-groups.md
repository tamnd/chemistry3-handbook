---
title: The leaps make groups
---

@fig:tea-fences is the graph of the opening with two fences. They stand where the price takes a leap. To the left of the first fence there is one electron. Between the fences there are eight, and two are left behind the second one.

::: figure fig:tea-fences {fig=s13-06-fences width=1}
Two leaps in the prices of sodium, and three groups of electrons. The number at each fence says how many times the price grows there.
:::

How do you find a leap without a feeling for it? Divide each price by the one before. @fig:tea-jumps-as-ratios does this for sodium. Two needles stand out, and all other steps are small.

::: figure fig:tea-jumps-as-ratios {fig=s13-06-jumps-as-ratios width=1}
Each price of sodium divided by the one before it. Without a leap the price grows 1.1 to 1.5 times.
:::

::: example ex:tea-sodium (Two leaps in a list)
The first three prices of sodium are 5.139, 47.29 and 71.62 eV. The steps are
$$ \frac{\qty{47.29}{}}{\qty{5.139}{}} = \qty{9.20}{} \quad\text{and}\quad \frac{\qty{71.62}{}}{\qty{47.29}{}} = \qty{1.51}{}. $$
The first step is a leap and the second one is not. Farther on, the ninth price is 299.9 eV and the tenth is 1465 eV:
$$ \frac{1465}{\qty{299.9}{}} = \qty{4.885}{}. $$
That is the second leap. So the eleven electrons stand in groups of 1, 8 and 2, counted from the outside.
:::

## What a leap means {#sec:tea-what-a-leap-means}

Ask the three questions about the first and the second electron of sodium.

1. *How large is the plus?* It is 11 for both. So this is not the reason.
2. *How far away?* We do not know yet.
3. *How many electrons between?* We do not know this either.

The first question cannot explain the leap. The charge that is left behind, +2 in place of +1, gives about a factor of two and not nine. So the reason must be in the other two. The second electron must sit much closer to the nucleus than the first one, with fewer electrons between.

Inside the group of eight there is no leap. So these eight have about the same distance. Then comes the next leap. The last two sit closer still, and nobody stands between them and the nucleus.

You have now found out something about a thing that no eye can see. The electrons of an atom are not all alike. They come in groups, one group outside the other.

::: definition def:tea-electron-shell (Electron shell) {lean="none: a word for a group that is found in measured prices"}
An **electron shell** is a group of electrons in an atom that have nearly the same distance from the nucleus and similar energies. A leap in the list of prices shows where one shell ends and the next one begins.
:::

The prices inside a shell still climb, because the charge that stays behind grows with each electron that is taken.

We count the shells from the inside. Sodium has 2 electrons in the first shell, 8 in the second and 1 in the third. We write this as 2, 8, 1. The prices come in the other order, because the outer electron is taken first. @fig:tea-shells-of-sodium puts the two side by side.

::: figure fig:tea-shells-of-sodium {fig=s13-06-shells-of-sodium width=1}
From the prices to the shells. The rings are a drawing for counting: a count, not a path. The nucleus is drawn far too large.
:::

This picture is wrong about the rings. No electron runs around the nucleus on a line, and none stays at one distance. The ring says only "these belong together, and those are farther out". Chapter 7 has a better picture.

The electrons in the outer shell are the *outer electrons*. Sodium has one. In @fig:tea-four-atoms-four-fences you can see what happens in the three elements after it.

::: figure fig:tea-four-atoms-four-fences {fig=s13-06-four-atoms-four-fences width=1}
The first six prices of four elements that follow each other [@kramida2024]. All four graphs have the same scale. The fence moves by one place each time.
:::

The first leap comes after one electron in sodium, after two in magnesium, after three in aluminium and after four in silicon. So the shells are 2, 8, 1 and 2, 8, 2 and 2, 8, 3 and 2, 8, 4. One more proton brings one more outer electron. The inner shells stay as they are.

## An atom without a name {#sec:tea-without-a-name}

Suppose that you get a list of prices and no name. @fig:tea-find-the-fence shows such an atom. A fence after the second bar is wrong, because the price only doubles there. After the fourth bar it grows six times. So the atom has four outer electrons.

::: figure fig:tea-find-the-fence {fig=s13-06-find-the-fence width=1 interactive=find-the-fence}
The same six prices twice. On the left the fence is a try. On the right it stands at the leap.
:::

You know even more here. The list ends after six prices. If these are all, the atom has six electrons and six protons, with the shells 2, 4. It is carbon.

::: example ex:tea-mystery (Which atom is it?)
The first four prices of an atom are 7.6, 15.0, 80.1 and 109 eV. The atom stands in the row of sodium. Which one is it?

The steps are
$$ \frac{\qty{15.0}{}}{\qty{7.6}{}} = \qty{2.0}{}, \qquad \frac{\qty{80.1}{}}{\qty{15.0}{}} = \qty{5.3}{}, \qquad \frac{109}{\qty{80.1}{}} = \qty{1.4}{}. $$
The leap comes after the second electron. So there are two outer electrons. In the row of sodium the shells are then 2, 8, 2, and that is 12 electrons. The element with 12 protons is magnesium.

Without the words "in the row of sodium" you could not be sure. Beryllium and calcium have two outer electrons as well.
:::

::: check chk:the-jumps-make-groups
1. The shells of an atom are 2, 8, 5. After which electron does the price take its first leap?
2. @fig:tea-fence-check shows all the prices of an atom. Where does the fence stand? What are the shells, and which element is it?
3. The leap from the ninth to the tenth electron of sodium is only 4.9 times, and the one before the second electron is 9.2 times. Does this say that the first shell is less important? Which question of @sec:tea-three-questions is the same for all these electrons?
:::

::: figure fig:tea-fence-check {fig=s13-06-fence-check width=1}
For @chk:the-jumps-make-groups. Seven prices, and no name.
:::
