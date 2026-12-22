---
title: The Mountains
---

What does a fourth electron do, and a fifth? Do they join the third, or does each new electron open a place of its own? Say what you expect. Then walk through the elements one by one, from hydrogen to argon, and let the instrument answer.

@fig:per-photoelectron-mountains has all eighteen spectra behind each other, like mountains in the evening. Hydrogen stands in front. Each step to the back is one proton and one electron more.

::: figure fig:per-photoelectron-mountains {fig=p1-07-photoelectron-mountains width=1}
The spectra of the first eighteen elements. The places of the peaks are measured [@kramida2024; @williams2000]. The area of a peak is drawn from the number of electrons in it. Peaks with the same name have the same colour.
:::

Do not read the numbers yet. Look at the shape. The peaks stand in five ridges, and each ridge runs from the front right to the back left. No peak stands outside a ridge. The places of the electrons are not spread over the whole axis. They come in groups, and the groups keep their order from one element to the next.

## Where a new ridge begins {#sec:per-where-a-ridge-begins}

Walk along the right edge of the picture, where the cheapest electron stands, and mark each element that begins a new ridge. You will write down 1, 3, 5, 11 and 13: hydrogen, lithium, boron, sodium and aluminium. @fig:per-areas-count-electrons has the same count in one strip.

These five numbers are the find of this section. Follow the first ridge. It begins at element 1. Element 2 adds its electron to the same ridge. Element 3 does not: it begins a new one. So the first ridge took in two electrons and then no more. The second ridge begins at 3 and the third at 5, and again there was room for two. The third begins at 5 and the fourth at 11, which makes six. The fourth begins at 11 and the fifth at 13: two. The fifth runs to argon, element 18, and has six there. What does element 19 do? Potassium begins again far to the right, at 4.3 eV, so the fifth ridge closed with six.

::: figure fig:per-areas-count-electrons {fig=p1-07-areas-count-electrons width=1}
Which ridge takes in the new electron of each element. The sizes 2, 2, 6, 2, 6 follow from the places where a new ridge begins.
:::

The groups have the sizes *2, 2, 6, 2, 6*. Nobody put these numbers in. They come from watching at which element a new peak shows up.

One group of electrons of the same kind in an atom is a **subshell**. Its name has a number and a letter, and Chapter 6 tells where both come from. An s subshell is one orbital and takes in two electrons. A p subshell is three orbitals of the same depth and takes in six. Chapter 6 counted these places with a theory. Here the same numbers come out of a measurement that knows nothing of the theory.

<!-- chb:allow W006 the depth of a level is an energy in eV -->
The mountains show more than that. Between the ridge of 1s and the ridge of 2s lies a wide empty valley. In argon, 1s sits 3206 eV deep, 2s sits at 326 eV and 2p at 248 eV. Then there is nothing until 29 eV. So the subshells form larger groups too, and the number in the name tells which. All subshells with the same number are one *shell*. The ridges 2s and 2p stay close together through the whole picture, and there is no peak between them and 1s, in no element.

::: example ex:per-neon (Three peaks, ten electrons)
A gas shows three peaks, as in @fig:per-pes-neon. Their depths are 870.2 eV, 48.5 eV and 21.6 eV, and their areas are as 1 to 1 to 3. Which element is it, if no other peak was missed?

The areas count the electrons, as far as this drawing goes. The deepest peak is 1s, and in each element from helium on it holds two electrons. So the areas mean 2, 2 and 6 electrons. The atom has $2 + 2 + 6 = 10$ electrons, and that is neon.

There is a second road. Look along the ridge of 1s for the depth 870.2 eV. It fits element 10 and no other. The neighbours have 697 eV and 1071 eV. One peak was enough.
:::

::: figure fig:per-pes-neon {fig=p1-07-pes-neon width=0.8}
Neon. The depths are measured, and the areas are drawn from the number of electrons: 2, 2 and 6.
:::

A word of care about areas. In a real spectrum the area also depends on how easily the light hits a cloud. X-rays hit the small, tight cloud of 1s far better than the wide cloud of 2p. So the area of a 1s peak and the area of a 2p peak are not in the ratio of their electrons. People who measure spectra divide each area by a known factor first. In our pictures this is done already. The argument with the new ridges does not need the areas at all, and that is why it came first.

## The same ridge sinks

<!-- chb:allow W006 the depth of a level is an energy in eV -->
Why do the ridges run to the left? Each element has one proton more than the one before it. The nucleus pulls harder, and each electron that was there already sits deeper. @fig:per-deeper-and-deeper shows this for 1s, drawn to scale. The well is 13.6 eV deep in hydrogen and 3206 eV in argon.

::: figure fig:per-deeper-and-deeper {fig=p1-07-deeper-and-deeper width=0.9}
The depth of the 1s electrons in eight elements, to scale. The line for hydrogen lies so near to the edge that you see no gap.
:::

<!-- chb:allow W006 the depth of a level is an energy in eV -->
That gives you a fingerprint. No two elements have the same depth of 1s. Among these eighteen, neighbours differ by 10 percent or more. For heavier atoms it is less, 9 percent from manganese to iron [@williams2000], but the instrument still tells them apart. An instrument that sees one deep peak knows the nucleus. This is how people find out which elements sit on the surface of a steel sheet or a contact lens. They shine X-rays on it and read the depths.

<!-- chb:allow W006 the depth of a level is an energy in eV -->
Now compare the ridges with each other. @fig:per-ridges-against-z has the same numbers as a graph. Each ridge begins at a depth of a few electronvolts and sinks from there. The electrons in 3s sit 5 eV deep in sodium and 29 eV in argon. The chemistry of an atom happens at the right edge of its spectrum, at depths of a few electronvolts. A flame or a battery has no more to offer. So it is the last ridge, and at most the last two, that a chemist can touch.

::: figure fig:per-ridges-against-z {fig=p1-07-ridges-against-z width=1}
The depth of each subshell against the element number, on a log axis. A filled circle is a single atom or a small molecule in a gas. An open circle is measured on a solid.
:::

There are two small steps back in the graph. The 2p electrons sit at 14.5 eV in nitrogen and at 13.6 eV in oxygen, though oxygen has one proton more. The 3p electrons do the same between phosphorus and sulfur. This is not an error of the measurement. The next section finds the reason.

Walk through @fig:per-ridge-walker yourself, if you read this on a screen. Stop before each step and say which will happen: the last peak grows, or a new one begins. After neon you will not be wrong any more.

::: figure fig:per-ridge-walker {fig=p1-07-ridge-walker width=1 interactive=ridge-walker}
Carbon, neon and sodium: the peaks and the places that they stand for. In the moving figure you walk from element to element and see which peak takes in the new electron.
:::

## What the drawing leaves out

<!-- chb:allow W006 the depth of a level is an energy in eV -->
Three things are simpler here than in the laboratory. First, not all elements are gases, and a deep electron in a piece of metal has another price than in a single atom. For the 1s electrons of lithium the tables have 54.7 eV in the metal and 64.4 eV in a free atom [@williams2000; @kramida2024]. Most of the large depths in our pictures are for solids. You see no difference on this axis, but you would see it in the numbers. Second, a p peak is in truth two peaks close together. In neon they lie at 21.6 and 21.7 eV. The spin of an electron is the reason, and we count the two as one. Third, some atoms have small extra peaks, because the ion that stays behind can be left in more than one state. The ridges stay what they are.

::: check chk:the-mountains
1. The spectrum of an atom has three peaks: 1s, 2s and 2p. Which elements can it be?
2. The 1s peak of an unknown element is at 543 eV. Use @fig:per-deeper-and-deeper. Which element is it?
3. In which elements does a new ridge begin? What do the first, second and fourth of them have in common, if you think of the opening of this chapter?
<!-- chb:allow W006 the depth of a level is an energy in eV -->
4. The 2p electrons sit 21.6 eV deep in neon and 38.0 eV deep in sodium. Why does the same subshell sink?
5. How would the mountains look if a p subshell had room for ten electrons? At which element would the ridge of 3s begin?
:::
