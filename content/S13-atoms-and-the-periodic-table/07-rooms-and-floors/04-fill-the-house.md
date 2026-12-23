---
title: Fill the house
---

You know the rooms. Now somebody gives you a number, say 15, and asks: where are the electrons of this atom? You need no instrument for the answer. You need the order in which the rooms fill.

An atom sends out light when an electron falls to a lower step, as Chapter 5 showed. When it has fallen as far as it can, it stays there. So in an atom that is left in peace, each electron has the lowest energy that is still free. Think of guests who arrive one by one, and each new guest takes the lowest free place.

Which place is the lowest? The lowest place is the one from which it costs most to take the electron away. @fig:roo-floor-plan-to-four has the list for the first 36 elements. It was found in measured light, and nobody made it up.

::: figure fig:roo-floor-plan-to-four {fig=s13-07-floor-plan-to-four width=1}
The order in which the subshells fill. Only the order counts here: the real distances are not equal.
:::

::: model mod:roo-order (The order of filling) {lean="none: an order found in measured spectra, and not a theorem"}
Up to krypton each new electron goes to the first free place of the list

1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p.

The list tells which electron the *next* element gets, when the nucleus also gets one more proton. Two elements do not follow it, chromium and copper.
:::

The list holds one surprise. After 3p you expect 3d. But 4s comes first.

## Back to potassium {#sec:roo-back-to-potassium}

This is the question that the house left open. Potassium has 19 electrons, and the first 18 sit as in argon. Now the last one has two places to choose from: a free room in 3d, or the room 4s. The measured energies decide (@fig:roo-four-s-under-three-d).

::: figure fig:roo-four-s-under-three-d {fig=s13-07-four-s-under-three-d width=1}
The last electron of sodium and of potassium. An arrow up to the dashed line is the price of taking the electron away. The empty step 3d is known from the light of potassium [@kramida2024].
:::

::: example ex:roo-potassium (Where is electron 19?)
If the last electron sat in 3d, you could take it away for 1.67 eV. In 4s it sits 2.67 eV deeper, so there it costs
$$ \qty{1.67}{}\ \mathrm{eV} + \qty{2.67}{}\ \mathrm{eV} = \qty{4.34}{}\ \mathrm{eV}. $$
The measured first price of potassium is 4.34 eV. So the electron is in 4s. A second witness is sodium. Its last electron is in 3s and costs 5.14 eV. The two prices are close, because each of the two electrons is the only one in a new shell.
:::

Why is 4s so low, although 4 is a higher floor than 3? Remember that the clouds lie over each other. An s cloud has some dots right beside the nucleus, and there the electron feels far more of the plus charge. A p cloud has fewer there, which is why 2s comes before 2p, and a d cloud has almost none. In potassium this counts for more than the number of the floor.

So the answer to your prediction is the second one. The third shell can hold more than eight. The last electron of potassium does not go there, because 4s has the lower energy.

::: pitfall pit:roo-diagonals (You need no trick to remember the order)
Many books show a table of subshells with slanted arrows. You may use it, but you have something better on the wall. Read the periodic table from left to right, row by row, as you read a page (@fig:roo-order-as-a-path). Each time you come to a new colour, a new subshell begins.
:::

::: figure fig:roo-order-as-a-path {fig=s13-07-order-as-a-path width=1}
The table is the list. Row 4 reads 4s, 3d, 4p.
:::

## One in each room first {#sec:roo-one-in-each-room}

Carbon has two electrons in 2p, and there are three rooms. Do the two share a room, or does each have its own?

Electrons push each other away. Two in one room have the same cloud, so they are often close together. Two in different rooms keep apart better, and this costs less energy. The light of carbon atoms agrees, and @fig:roo-one-each-first shows the result. With the two electrons in two rooms and both arrows up, the atom has its lowest energy. The next state lies 1.26 eV higher [@kramida2024].

::: model mod:roo-one-each-first (Hund's rule) {lean="none: a rule found in spectra, and not a theorem"}
In a subshell with several rooms each room first gets one electron, and all these arrows point the same way. Only when no room is empty does a second electron come into a room.
:::

::: figure fig:roo-one-each-first {fig=s13-07-one-each-first width=1}
Three neighbours in the table. The last line shows what the carbon atom does not do when it is left in peace.
:::

An electron without a partner in its room is called *unpaired*. Carbon has two of them, nitrogen has three and oxygen has two. The fourth electron of oxygen must go into a room where one is already. Keep this in mind. It explains one of the small dips in the saw of Chapter 6, and Chapter 10 comes back to it.

## Write it down {#sec:roo-write-it-down}

It takes long to draw the boxes each time. There is a short way to write the same thing. @fig:roo-how-to-write-it shows it for sodium.

::: figure fig:roo-how-to-write-it {fig=s13-07-how-to-write-it width=1}
How to read the signs. The small raised numbers together give all the electrons of the atom.
:::

::: informal (In this book we say)
The [electron configuration]{.idx} of an atom is the list of its subshells with the number of electrons in each. We write $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^6\,3\mathrm{s}^1$ and say "one s two, two s two, two p six, three s one".
:::

The small raised number is a count. It is not a power: $2\mathrm{p}^6$ does not mean that something is multiplied six times.

::: example ex:roo-phosphorus (Fifteen electrons)
Phosphorus has 15 electrons. Go along the list and take away what each subshell holds.

| subshell | takes | left |
|:--|--:|--:|
| 1s | 2 | 13 |
| 2s | 2 | 11 |
| 2p | 6 | 5 |
| 3s | 2 | 3 |
| 3p | 3 | 0 |

So phosphorus is
$$ 1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^6\,3\mathrm{s}^2\,3\mathrm{p}^3. $$
Check the sum: $2 + 2 + 6 + 2 + 3 = 15$. The three electrons in 3p have three rooms, so each has its own, and phosphorus has three unpaired electrons. In shells this is 2, 8, 5, and Chapter 6 would write the same.
:::

The inner part is the same again and again. The first ten electrons of phosphorus sit as in neon. So we write [Ne] for them, and phosphorus becomes $[\ce{Ne}]\,3\mathrm{s}^2\,3\mathrm{p}^3$. Only a *noble gas* stands in such brackets, one of the gases in the last column of the table: helium, neon, argon, krypton and those below. @fig:roo-short-with-noble-gas shows the step for sodium.

::: figure fig:roo-short-with-noble-gas {fig=s13-07-short-with-noble-gas width=1}
A noble gas in brackets stands for all its electrons. What comes after it is what other atoms meet first.
:::

From scandium on there is a small question of style. The electrons fill 4s before 3d, but we write 3d before 4s, so that the shells stand in order. Iron with its 26 electrons is $[\ce{Ar}]\,3\mathrm{d}^6\,4\mathrm{s}^2$. Some books turn the two round. They mean the same atom.

Now fill the house yourself. @fig:roo-fill-to-krypton has six elements as a still picture. In the moving figure you can choose each of the 36.

::: figure fig:roo-fill-to-krypton {fig=s13-07-fill-to-krypton width=1 interactive=fill-to-krypton}
Six elements in the order of filling. In the moving figure you add one electron after the other and see the signs change.
:::

## Two that do not follow {#sec:roo-two-that-do-not-follow}

Try element 24, chromium. The list gives $[\ce{Ar}]\,3\mathrm{d}^4\,4\mathrm{s}^2$. The light of chromium atoms says something else: $[\ce{Ar}]\,3\mathrm{d}^5\,4\mathrm{s}^1$. The same happens at copper (@fig:roo-chromium-and-copper).

::: figure fig:roo-chromium-and-copper {fig=s13-07-chromium-and-copper width=1}
The list against the measurement [@kramida2024]. The marked electron stands in 3d and not in 4s.
:::

In these atoms 3d and 4s lie so close that a small thing tips the scale. In chromium the arrangement of the list lies 0.96 eV higher than the real one. The full reason needs more than a school book has. You may read that "half full is stable" or "full is stable". That is only another way to say what was measured, and it does not say why.

So 34 of the first 36 elements follow the list. Learn the two others by name, and do not be angry with the list. A rule that is right 34 times out of 36 is a good servant, as long as you know where it fails.

::: check chk:fill-the-house
1. Write the configuration of silicon, element 14, in full and then with a noble gas in brackets.
2. How many unpaired electrons has silicon? How many has sulfur?
3. Which element is $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^5$?
4. A friend writes $[\ce{Ar}]\,3\mathrm{d}^2$ for calcium. Which mistake is this, and what is right?
:::
