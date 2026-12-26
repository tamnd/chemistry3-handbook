---
title: Problems
---

$R = 8.3145$ J/(K mol). The other constants of nature are in the front of the volume. All entropies are for one mole. A "good" setting is one that keeps the rules.

::: exercise exr:lef-row-of-three {level=1 kind=derivation}
**Count it first.** Three water molecules stand in a row: A, B and C. A and B share one line, and so do B and C. The other lines end in the air, and their hydrogen atoms may be near or far.

*(a)* How many ways has A before B and C are there?

*(b)* A is set. In how many ways can B be put in? Treat both cases for the line between them.

*(c)* How many ways has the row of three?

*(d)* How many ways has a row of $N$? Did this count use an "if"?
:::

::: exercise exr:lef-three-ends {level=1 kind=computation}
A molecule has the form of a flat star with three arms, and one arm is a little different from the other two. In the crystal the molecule can lie in three ways, and the energy is nearly the same.

*(a)* How large is the leftover entropy at most?

*(b)* The gap between the two accounts of such a crystal is 9.0 J/(K mol). How many ways for each molecule does this mean?

*(c)* Another crystal of this kind has a gap of 0.3. What would you say about it?
:::

::: exercise exr:lef-name-the-setting {level=1 kind=context views=true}
One oxygen atom has four lines: up, right, down and left. Write N for a hydrogen atom that is near, and F for one that is far. So NNFF means near on the lines up and right.

*(a)* Write down all settings with two N. How many are there?

*(b)* Draw the settings NFNF and NNFF as molecules, and then with arrows. An arrow points away from the atom where the hydrogen is near.

*(c)* In a real molecule the two bonds make an angle of about 105°, and in the flat drawing they make 90° or 180°. Is this a mistake of the count or of the drawing? Look at @fig:lef-six-ways.
:::

::: exercise exr:lef-which-remembers {level=1 kind=context}
For each solid decide: does it keep entropy near 0 K, and how much at most? Say which question decides.

*(a)* Argon. Its atoms are balls.

*(b)* $\ce{NNO}$, a rod with two ends that are nearly alike.

*(c)* Hydrogen chloride, a rod with a strong plus end and a strong minus end. Its crystal falls into order at 98 K.

*(d)* A crystal of $\ce{CO2}$, a rod with two *equal* ends.

*(e)* A window pane.
:::

::: exercise exr:lef-four-ways {level=2 kind=computation}
A molecule has the form of a tetrahedron with four arms. Three of them are alike, and the fourth one has nearly the same size.

*(a)* In how many ways can it lie on its place, and what is the leftover entropy at most?

*(b)* A careful measurement gives a gap of 10.1 J/(K mol). How many ways are this for each molecule?

*(c)* Suppose that the fourth arm sits in the best direction with the share $p$, and in each of the other three with the share $(1-p)/3$. Show that $p = 0.5$ gives about 10.3 J/(K mol).

*(d)* Why can you not say from the gap by itself that (c) is the right picture?
:::

::: exercise exr:lef-other-heat {level=2 kind=data}
A student takes the first account of steam apart (@ex:lef-account-from-heats). In an old notebook she finds 44.9 kJ/mol for the heat of evaporation at 25 °C and not 44.01.

*(a)* What does the first account give with this number? How large is the gap now?

*(b)* She writes: "The leftover entropy was a mistake." Which test can she do with the pressures of steam, without a heater? Use 2339 Pa at 293.15 K and 4247 Pa at 303.15 K.

*(c)* What does the test say?
:::

::: exercise exr:lef-other-nets {level=2 kind=derivation}
The short count works for other nets, too (@fig:lef-triangles).

*(a)* At each point of a net $z$ lines meet, and at a good point half of their arrows go in and half go out. How many lines are there for each point? Show that the short count gives
$$ w = 2^{z/2}\,\frac{1}{2^z}\binom{z}{z/2}, $$
where the last sign counts the ways to choose half of the lines.

*(b)* Compute $w$ for $z = 2$, 4 and 6.

*(c)* For $z = 2$ the net is a chain that closes to a ring. Count its good settings in full. Does the result agree with (b)?

*(d)* On a net of triangles with only four points and joined edges, a program found 152 good settings. How many ways are this for each point? Compare with (b), and say why the short count is so poor here.
:::

::: figure fig:lef-triangles {fig=p6-09-problem-net-of-triangles width=1}
For @exr:lef-other-nets. A net of triangles, with six lines at each point, three arrows in and three out.
:::

::: exercise exr:lef-mixed-salt {level=2 kind=computation}
In a crystal 30 % of the halide places hold bromide ions and 70 % hold chloride ions, set at random.

*(a)* How large is its leftover entropy?

*(b)* How large is it with 3 % bromide? Is this a tenth of (a)?

*(c)* A chemist makes the same crystal so slowly that chloride and bromide ions lie in layers that take turns, without a fault. What is the leftover entropy now? Did the composition change?
:::

::: exercise exr:lef-heavy-ice {level=2 kind=context}
Heavy water $\ce{D2O}$ freezes at 3.8 °C, and its ice has the same net.

*(a)* How large is the leftover entropy of pure heavy ice? Which numbers in the count change, compared with ordinary ice?

*(b)* Now mix equal amounts of $\ce{H2O}$ and $\ce{D2O}$. The atoms change places in the liquid until each hydrogen place holds H or D at random. Then the water freezes. How much entropy comes on top?

*(c)* The steam from this ice has $\ce{H2O}$, HDO and $\ce{D2O}$. Will the part of (b) show up as a gap between the two accounts, if the second one counts three *different* gases, each by itself and not mixed? And what if it counts their mixing, too?
:::

::: exercise exr:lef-turn-a-ring {level=2 kind=derivation views=true}
Take the sheet of the lab with four points and eight lines A to H (@fig:lef-lab-sheet). Begin with the way RRRR DDDD.

*(a)* Draw it with arrows, and then with water molecules.

*(b)* The two arrows A and B make a closed ring, because the edges are joined. Turn it. Which way of the list in @sec:lef-lab-result do you get? Which other rings of two arrows are there?

*(c)* Follow the arrows A, G, D and F. Do they make a ring, too? Turn it, and find the way in the list.

*(d)* Use only rings that pass no point twice. How many of them must you turn to get from RRRR DDDD to LLLL UUUU?
:::

::: exercise exr:lef-is-this-a-test {level=2 kind=data}
**Is this a test?** For the entropy of steam at 25 °C and 1 bar here are three numbers in J/(K mol): 188.71 from this book, 188.83 from the JANAF tables [@janaf1998], and 188.81 from the heats of @ex:lef-account-from-heats with $R\ln\tfrac32$ added.

*(a)* The first two agree to 0.06 %. Does this show that ice has leftover entropy?

*(b)* The third one agrees with them, too. What does this show? Which assumption went into it?

*(c)* The uncertainty of the third number is 0.2. Could it tell Pauling's 3.37 from the better count, 3.41?

*(d)* Name a measurement that would shake the whole story if it came out differently.
:::

::: exercise exr:lef-count-as-mean {level=3 kind=derivation}
The short count as a mean over all settings. By the first rule, a sheet with $N$ points has $2^{2N}$ settings. Take one of them by chance.

*(a)* Show that the chance for one given point to be good is exactly 3/8.

*(b)* Two points share *one* line. Show that the chance that both are good is exactly $(3/8)^2$. So these two do not know of each other.

*(c)* Now two points share *two* lines, as in the sheet with four points. Count the 64 settings of the six lines that touch them. Show that both are good in 10 of 64. Compare with $(3/8)^2$.

*(d)* So on which side does the short count go wrong when the net has small rings? Test your answer with the numbers of @ex:lef-sheets.
:::

::: exercise exr:lef-thin-strip {level=3 kind=derivation}
Make the sheet as thin as possible: a row of $N$ points, closed to a ring. The upright line of each point leaves it at the top and comes back to the *same* point from below.

*(a)* The arrow on the upright line of a point: how many arrows does it bring in, and how many out?

*(b)* What does the ice rule now ask of the level arrows?

*(c)* Count all good settings. How many ways are this for each point in a long strip?

*(d)* The strip gives 2, and the sheet without end gives 1.54. Is there a mistake? Which rings does the strip have that the large sheet has not?
:::

::: exercise exr:lef-how-long-to-rest {level=3 kind=estimation}
You want to make ordered ice out of pure water, with no trace of a catalyst. The order is stable only below 72 K.

*(a)* At 102 K a molecule needs 4000 s for a turn, and the hill is $\varepsilon/k = 2970$ K. Down to which temperature is one turn done within a year?

*(b)* Suppose that a crystal needs ten turns of each molecule to find its order. How long would it take at 72 K? And at 60 K?

*(c)* Suppose that with a trace of potassium hydroxide the crystal needs ten days at 72 K for the same ten turns. (The ten days are our guess, and not a measured number.) By which factor does the trace make the turns faster?

*(d)* There is much ice at about 50 K far from the Sun, and it is as old as the planets, 4.5 billion years. Would you expect order there? What could spoil your estimate?
:::

::: exercise exr:lef-bump {level=3 kind=data}
Ice with a trace of potassium hydroxide is kept in the cold for a long time and then warmed. At 72 K it takes up extra heat in a sharp peak. From the leftover entropy one expects a certain heat, and 82 % of it was found. (The number comes from work on heavy ice [@kozliak2008, section 4]. We use it here for ordinary ice.)

*(a)* The order breaks at 72 K. With @eq:lef-pauling, how much heat do you expect for one mole?

*(b)* How much was found?

*(c)* First reading, and it is ours: a part of the ice was too slow and never found its order. How much entropy did the sample then keep near 0 K? How many ways is this for each molecule?

*(d)* Second reading, from the paper: all of the ice was in order. But the forces between the molecules change while it gets warm, and this takes a part of the energy *before* the peak. How much entropy did the sample then keep near 0 K? Where is the rest of the heat?

*(e)* Name one test that tells the two readings apart.
:::
