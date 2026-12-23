---
title: Exercises
---

You can do problems 1 to 14 and 16 with a pencil, and no problem needs a computer. The masses are in g/mol: H 1.008, C 12.011, N 14.007, O 15.999, Na 22.990, Mg 24.305, Al 26.982, P 30.974, S 32.06, Cl 35.45, K 39.098, Ca 40.078, Fe 55.845, Co 58.933, Cu 63.546. The formulas are here to be read and counted, and no problem is a plan for something to do with a substance.

## First steps

::: exercise exr:hlo-read-eight-lines {level=1 kind=computation}
@fig:hlo-problem-loop has a program of eight lines.

(a) What does it print? Go through the round character by character, and write down `n`.

(b) What would it print for `CH3COOH`?

(c) A friend says: "It counts the elements." Is she right? Say in one sentence what the program counts.
:::

::: figure fig:hlo-problem-loop {fig=f5-01-problem-read-loop width=0.85}
For @exr:hlo-read-eight-lines. The line with `range` goes through the characters of the text one after the other and calls each of them `r`.
:::

::: exercise exr:hlo-three-salts {level=1 kind=computation}
Draw the pile for each formula after every step, and then compute the molar mass.

(a) $\ce{K2CO3}$ (b) $\ce{(NH4)2SO4}$ (c) $\ce{Ca3(PO4)2}$
:::

::: exercise exr:hlo-count-bytes {level=1 kind=computation}
How many characters and how many bytes has each text? A letter of English, a digit, a bracket and a space have one byte, the middle dot and the sign ° have two.

(a) `Fe2O3` (b) `MgSO4·7H2O` (c) `KAl(SO4)2·12H2O` (d) `25 °C`
:::

::: exercise exr:hlo-which-is-legal {level=1 kind=context views=true}
Here are five labels that somebody typed: `MgCl2`, `MgCL2`, `CaOH)2`, `CaOH2`, `He(LiNe)2`.

(a) Which of them does our program refuse, and at which place?

(b) `CaOH2` was meant to be slaked lime. The program reads it without a word. Which atoms does it count, and which mass does it print?

(c) Draw the ions in one unit of $\ce{Ca(OH)2}$. Then try to draw the same for the text `CaOH2`. What goes wrong with the charges?

(d) Can you see the difference between the two texts on the white powder in the jar? Who must find the mistake, then?
:::

## One more idea

::: exercise exr:hlo-largest-ten {level=2 kind=estimation}
How many atoms can a formula count, if its text has only ten characters?

(a) Our program takes numbers with at most six digits. Try the forms `(H99...)99...` with ten characters in all. Where should the digits stand, so that the count is largest?

(b) Without the limit of six digits a formula without brackets can count more. Which one?

(c) A small grain of salt weighs about 0.1 mg. Estimate the number of its ions, with 58.44 g/mol and $6.0 \times 10^{23}$ for each mole. Does the largest formula of ten characters come near it?
:::

::: exercise exr:hlo-square-brackets {level=2 kind=context}
The formula in @fig:hlo-problem-square belongs to a complex of cobalt. The square brackets hold the metal with everything that is bound to it.

(a) Which of the six rules must change, so that the program reads this formula? Write the new sentences.

(b) Somebody types `[Co(NH3]6)Cl3`. With your new rules, does the program notice? If not, what must it write down when a bracket opens?

(c) Compute the molar mass.
:::

::: figure fig:hlo-problem-square {fig=f5-01-problem-square-brackets width=0.9}
For @exr:hlo-square-brackets. The same formula as a text and as boxes in boxes.
:::

::: exercise exr:hlo-charges {level=2 kind=derivation}
Our program does not read charges. Let us add them, for the sulfate ion $\ce{SO4^2-}$.

(a) Somebody proposes to type `SO42-`. What does the program count before it comes to the minus sign? Why can no rule save this way of writing?

(b) So we put a sign in front of the charge: `SO4^2-`. Write a rule for `^`. Where may it stand, what follows it, and what goes into which box? Do not forget `Na^+`.

(c) Two more electrons make the ion a little heavier than its atoms. One mole of electrons has 0.000549 g. Does the third decimal of the molar mass change?
:::

::: exercise exr:hlo-off-by-seventeen {level=2 kind=data}
A colleague has written his own program. He compares it with the labels on four bottles. The numbers are computed for this problem.

| Formula | His program (g/mol) | Label (g/mol) |
| ---------- | --: | --: |
| `NaOH` | 39.997 | 39.997 |
| `Mg(OH)2` | 41.312 | 58.319 |
| `Ca(OH)2` | 57.085 | 74.092 |
| `Al(OH)3` | 43.989 | 78.003 |

(a) Compute the differences. What do they have in common?

(b) Which rule does his program break?

(c) Foretell what it prints for $\ce{(NH4)2SO4}$. The right answer is 132.134.

(d) He says: "Two bottles were right yesterday, so the program is good." Which formulas will always come out right?
:::

::: exercise exr:hlo-ten-labels {level=2 kind=data}
These ten labels are in the file `examples/F5/data/01-ten-labels.txt`. They are invented, and two of them cannot be read.

```text
H2O               MgSO4·7H2O
NaCl              Ca(OH2
C12H22O11         KAl(SO4)2·12H2O
NaHC03            CuSO4·5H2O
CaCO3
CH3COOH
```

(a) Find both. Give the place, and say what was found and what was expected.

(b) One of the two is hard to see. How could it get into the list, and why did the person who typed it not notice?

(c) A program that is too kind reads `03` as the number 3. Which atoms does it count for this label, and which mass does it print? Compare with the right 84.006.
:::

::: exercise exr:hlo-smallest-counterexample {level=2 kind=context views=true}
Three programs have one wrong rule each:

- *A.* A number counts for the atom before it, also behind a bracket.
- *B.* A symbol has one letter. A small letter is passed over.
- *C.* The round stops one place too early, as in @sec:hlo-slip.

(a) Find for each rule the shortest text for which the program gives a wrong answer or none. It need not be a real substance.

(b) Now find for each one a real substance that shows the mistake.

(c) Take A with $\ce{Ca(OH)2}$. Draw the particles that the wrong program believes in, and beside them the right ones. Would you see the mistake in the mass, in the drawing, or on the powder?
:::

## One step further

::: exercise exr:hlo-grammar {level=3 kind=derivation}
All formulas that our program can read fit into three lines. Read "→" as "is built from", a part in ⟨ ⟩ may be left out, and a star means "as often as you like".

```text
formula → group ( dot ⟨number⟩ group )*
group   → part ( part )*
part    → symbol ⟨number⟩   or   "(" group ")" ⟨number⟩
```

(a) Show how `Ca(OH)2` is built. Begin with "formula", and replace one word at a time.

(b) Which line refuses each of these: `Ca()2`, `·H2O`, `2H2O`, `Ca(OH·H2O)`?

(c) In the third line a part has a group in it, and a group has parts. So the lines call each other in a circle. Which thing on your table in @lab:hlo-be-the-parser is there because of this circle?

(d) Change the lines so that square brackets are allowed as well, each kind with its own partner.
:::

::: exercise exr:hlo-share-of-water {level=3 kind=computation}
The program gives you molar masses. What does it need to give you the percentage of water in a hydrate?

(a) Write a recipe with two calls of the program, one for the whole formula and one for the salt without its water. Do it for blue vitriol.

(b) Do the same for $\ce{MgSO4.7H2O}$ and $\ce{Na2SO4.10H2O}$. The program prints 246.466, 322.186 and, for the salts without water, 120.361 and 142.036.

(c) An instrument reports that a sample of blue vitriol lost 28.9 percent of its mass. How many of the five water molecules have left? Which formula is left?
:::

::: exercise exr:hlo-not-whole {level=3 kind=context}
In @sec:sal-not-whole you met crystals of iron oxide in which some places are empty. The formula is then, for example, $\mathrm{Fe_{0.94}O}$.

(a) What does our program say to `Fe0.94O`? Is this a mistake of the program?

(b) Which kind of box holds the counts now, and which kind would you need?

(c) Write a new rule 3 that reads such numbers. Compute the molar mass.

(d) People also type a full stop for the dot of a hydrate, as in `CuSO4.5H2O`. Find a text that can be read in two ways if your program allows both. What do you decide?
:::

::: exercise exr:hlo-parser-backwards {level=3 kind=derivation}
Now the other way: from a list of atoms to a formula. Most databases write the elements in one fixed order, the order of Hill (@def:sym-hill). Carbon comes first and hydrogen second, and then all others by the alphabet. If there is no carbon, all of them, hydrogen too, go by the alphabet.

(a) Write the formulas for these lists: C 2, H 4, O 2. H 8, N 2, O 4, S 1. Ca 1, O 2, H 2.

(b) Write the rules for a program in at most six lines. When do you write the number, and when not?

(c) You send `CH3COOH` through the parser and then back through your new program. What comes out? What was lost on the way?

(d) Can a program find out from $\ce{C2H4O2}$ which substance it was?
:::

::: exercise exr:hlo-four-characters {level=3 kind=estimation}
How many texts with four characters are formulas that our program can read? Leave out brackets and dots. Then there are 62 signs: 26 capitals, 26 small letters and 10 digits. Among the 118 elements 14 have a symbol with one letter, and 104 have two.

(a) How many texts of four characters can you make from 62 signs?

(b) Count the formulas that have only letters. There are three patterns: four symbols with one letter, two symbols with two letters, and one with two and two with one. In how many orders can the last one stand?

(c) With digits the full count is 310,004. We counted it with a program. What share of all texts is this?

(d) A cat walks over the keyboard and types four of the 62 signs. How likely is it that the program finds nothing wrong? Why is a tired person more dangerous than the cat?
:::

::: exercise exr:hlo-kind-to-everybody {level=3 kind=computation}
A colleague wants to be kind to people who type `nacl`. His program first makes every letter a capital. Then it goes from the left to the right. If the next two letters together are the symbol of an element, in whatever size, it takes both. If not, it takes one.

(a) Do it by hand for `NaCl`, `KOH`, `CO2`, `CaCO3` and `HF`. For which does the right list come out?

(b) Which mass does his program print for $\ce{CaCO3}$, and which for $\ce{CO2}$? The right ones are 100.086 and 44.009.

(c) He says: "Then I try the one-letter symbols first." What happens to `NaCl` now?

(d) No order of the two questions can save his program. Why not? Mend it with one change, and say what it should do with `nacl`.
:::
