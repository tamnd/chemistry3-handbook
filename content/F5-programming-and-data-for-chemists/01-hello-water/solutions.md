---
title: Solutions
---

## Check yourself

::: answer chk:a-program-is-a-recipe
1. A prints 3, B prints `2+2`, C prints `22`, and D prints 32. In B the quotation marks make a text, and a text is not worked out. In C two texts are put one behind the other. In D the box got a new value before it was used.
2. The name becomes `"CH4"`, the line for oxygen becomes `carbon := 12.011`, and the sum becomes `carbon + 4*hydrogen`. It prints 16.043.
3. `atoms` is an `int` and `hydrogen` a `float64`. She writes `mass := float64(atoms) * hydrogen`.
4. The program keeps the rules of Go, and it will start. You do not know whether the sum is the right one for your question.
:::

::: answer chk:one-letter-at-a-time
1. `C`, `8`, `H`, `9`, `N`, `O`, `2`. There are seven characters and seven tokens, since here no token has more than one character.
2. `NaCl` gives `Na`, `Cl`. `NACL` gives `N`, `A`, `C`, `L`. `nacl` gives four pieces, because each small letter stands without a capital. `Cut` does not ask whether a piece is an element.
3. First 0, then 6, then $6 \times 10 + 0 = 60$.
4. Only for `CaO`. Its last symbol has one letter, and the program looks for a small letter behind the end of the text. In `CO2` a digit follows the O, and in `NaCl` the last letter already belongs to a symbol.
:::

::: answer chk:the-pile-of-open-brackets
1. C is wrong. The O was written on the lower list. Rule 4 says: add it to the *top* list.
2. One. The bracket is closed by then. The list has N 2, H 8, and at the end C 1, O 3 as well.
3. Three lists, and one list.
4. All formulas without a bracket will do: $\ce{H2O}$, $\ce{CO2}$, sugar $\ce{C12H22O11}$, baking soda $\ce{NaHCO3}$, chalk $\ce{CaCO3}$. So a kitchen will hardly ever show you the mistake.
:::

::: answer chk:a-dot-and-two-bytes
1. A has 3 characters and 3 bytes, B 12 and 13, C 4 and 5, D 2 and 3.
2. H 20, and O $3 + 10 = 13$.
3. The bytes. Each middle dot has two bytes and is one character, and 200 dots give 200 too many.
4. The small 2 takes three bytes and the plain 2 only one. `H₂O` has three characters and 5 bytes.
:::

::: answer chk:when-the-input-is-wrong
1. D is the worst, then come A, B and C. An answer like "error 22" stops you, and you look for the fault. A wrong mass that looks like a right one goes into your notebook.
2. To `Oh`: position 1, found "Oh", which is no element, with the question whether you mean "OH". To `CaOH)2`: position 5, found a closing bracket, but no bracket is open. To `[Co(NH3)6]Cl3`: position 1, found "[", and only round brackets are read.
3. No. It reads nitrogen monoxide with 30.006 g/mol, and that is a good formula. You need a second piece of information in the list, such as the mass or the number of the element, and then you compare the two.
4. A 0 makes the sum too small, and the result looks like any other. A list that goes through with a wrong number in it is worse than a list that stops. The program can go on with the next line and say which one it left out.
:::

## First steps

::: answer exr:hlo-read-eight-lines
(a) 3. (b) 6. (c) No. It counts the capitals in the text.
:::

::: solution exr:hlo-read-eight-lines
(a) In `C6H12O6` the box `n` goes up at C, at H and at O, and stays the same at each digit. In the end it is 3.

(b) The capitals of `CH3COOH` are C, H, C, O, O, H. So it prints 6, although there are three elements.

(c) Each symbol has exactly one capital, so the program counts how many symbols *stand in the text*. This is the number of elements only if no symbol comes twice. The first example fits by luck, and a test with one example would not have found it.
:::

::: answer exr:hlo-three-salts
(a) 138.204 g/mol. (b) 132.134 g/mol. (c) 310.174 g/mol.
:::

:::: solution exr:hlo-three-salts
(a) There is no bracket, so the pile has one list all the time: K 2, C 1, O 3. The mass is $2 \times 39.098 + 12.011 + 3 \times 15.999 = 138.204$.

(b) @fig:hlo-answer-pile has the six states. The end is N 2, H 8, S 1, O 4, and the mass is $2 \times 14.007 + 8 \times 1.008 + 32.06 + 4 \times 15.999 = 132.134$.

::: figure fig:hlo-answer-pile {fig=f5-01-answer-pile width=1}
The pile for $\ce{(NH4)2SO4}$, one state after each step.
:::

(c) Ca 3 lies below. The bracket gives P 1 and O 4 on top, and the number 2 makes P 2 and O 8 of it. The mass is $3 \times 40.078 + 2 \times 30.974 + 8 \times 15.999 = 310.174$.
::::

::: answer exr:hlo-count-bytes
(a) 5 and 5. (b) 10 and 11. (c) 15 and 16. (d) 5 and 6.
:::

::: solution exr:hlo-count-bytes
Count the characters first, and do not forget the brackets and the space. Then add one for each sign that has two bytes. In (b) and (c) this is the dot, in (d) the °. The number of water molecules does not matter: `12` is two characters and two bytes, as any two digits are.
:::

::: answer exr:hlo-which-is-legal
(a) `MgCL2` at place 4 and `CaOH)2` at place 5. (b) Ca 1, O 1, H 2, with 58.093 g/mol. (c) The charges do not cancel. (d) No.
:::

::: solution exr:hlo-which-is-legal
(a) In `MgCL2` the C is carbon, and at place 4 stands an L, which is no element. In `CaOH)2` a bracket closes at place 5, and none was open. The other three are read without a word, also `He(LiNe)2`, which nobody will find in a jar.

(b) The 2 stands behind the H and counts the H only. So $40.078 + 15.999 + 2 \times 1.008 = 58.093$. The right mass is 74.092.

(c) In $\ce{Ca(OH)2}$ one $\ce{Ca^2+}$ stands beside two $\ce{OH-}$, and the charges cancel. For `CaOH2` you have one calcium, one oxygen and two hydrogen atoms. With one $\ce{Ca^2+}$ and one $\ce{OH-}$ a plus charge is left over, and there is a hydrogen atom that belongs to nothing. A person who draws the ions sees it at once.

(d) The powder is white in both cases, because it is the same powder. The program does not see it, and it does not add up charges either. So the person who knows what is in the jar must find the mistake.
:::

## One more idea

::: answer exr:hlo-largest-ten
(a) `(H9999)999` or `(H999)9999`, with 9,989,001 atoms. (b) `H999999999`, with 999,999,999 atoms. (c) About $2 \times 10^{18}$ ions. The formula does not come near it.
:::

::: solution exr:hlo-largest-ten
(a) Two brackets and one letter take three characters, and seven are left for digits. The two numbers multiply. With four and three digits you get $9999 \times 999 = 9{,}989{,}001$. If you share the seven digits as six and one, it is only $999{,}999 \times 9 = 8{,}999{,}991$. The product is largest when the two numbers have nearly the same length. If you also use the dot, you win one atom more: `H·9999H999` has ten characters and counts $1 + 9999 \times 999 = 9{,}989{,}002$.

(b) One letter and nine digits: 999,999,999, a hundred times more than in (a). Our program refuses this one, because its limit is six digits.

(c) $\qty{0.1}{mg} = \qty{1e-4}{g}$, and $10^{-4}/58.44 = 1.7 \times 10^{-6}$ mol. This is $1.0 \times 10^{18}$ units with two ions each, so about $2 \times 10^{18}$ ions. The largest formula of (a) is 200 thousand million times smaller. A formula does not count the ions in a grain, and it was never meant to. It counts what one unit has.
:::

::: answer exr:hlo-square-brackets
(a) Rules 5 and 6 must name both kinds of brackets. (b) Not without more work: the program must write down which kind was opened. (c) 267.469 g/mol.
:::

::: solution exr:hlo-square-brackets
(a) Rule 5: "Opening bracket, `(` or `[`: put a new, empty list on top." Rule 6: "Closing bracket, `)` or `]`: take the top list off, and add it to the list below as many times as its number says." Rule 3 already says "behind a closing bracket" and now means both kinds.

(b) With these rules the program reads `[Co(NH3]6)Cl3` without a word. It takes `]6` for the end of the round bracket, and it even gives the right mass. But the text is wrong, and in another formula the result would be wrong as well. So on the pile you need, beside each list, the bracket that opened it. When one closes, compare: a `[` waits for a `]`. If it is the other kind, say the place of both.

(c) Co 1, N 6, H 18, Cl 3: $58.933 + 6 \times 14.007 + 18 \times 1.008 + 3 \times 35.45 = 267.469$.
:::

::: answer exr:hlo-charges
(a) S 1 and O 42. (b) `^` stands once, at the end. Digits and then `+` or `-` follow. (c) Yes, by one in the third decimal.
:::

::: solution exr:hlo-charges
(a) The digits behind the O are read as one number, 42. The text does not say where the count of atoms ends and where the charge begins. `SO42-` could mean 4 atoms and the charge 2−, or 42 atoms and the charge 1−. What is not in the text cannot be found by a rule. You can only guess from your chemistry.

(b) "*The sign `^`:* it stands at most once, behind the last group, when no bracket is open. Behind it come digits or none, and then `+` or `-`, and nothing after that. The digits are the size of the charge; if there are none, it is 1." The result goes into a box of its own with the kind `int`, and not into the list of atoms. `Na^+` is then +1, and `SO4^2-` is −2.

(c) The atoms have 96.056 g/mol. Two moles of electrons add $2 \times 0.000549 = \qty{0.0011}{g}$, so the ion has 96.057. The third decimal of the sum changes by one. For work with a balance this does not matter. The atomic weight of sulfur is open by 0.02, and that is about 20 times as much as the two electrons. For the mass of a single ion in a mass spectrometer, where each atom is one known isotope, they do matter.
:::

::: answer exr:hlo-off-by-seventeen
(a) 0, 17.007, 17.007 and 34.014: whole multiples of the mass of OH. (b) He leaves out the number behind the bracket. (c) 114.095. (d) All formulas without a number behind a bracket.
:::

::: solution exr:hlo-off-by-seventeen
(a) The difference is 0, 1, 1 and 2 times 17.007, and $15.999 + 1.008 = 17.007$. It is always one OH less than the number behind the bracket.

(b) His program takes the top list off the pile and adds it once, whatever number follows. This is the half of rule 6 that says "as many times as its number says".

(c) One $\ce{NH4}$ is missing, with $14.007 + 4 \times 1.008 = 18.039$. So it prints $132.134 - 18.039 = 114.095$.

(d) Formulas without a bracket, such as `NaOH`, and those in which no number stands behind the bracket. The two bottles of yesterday were probably of this kind. A test must contain the case that could go wrong.

It is good practice to look at a difference and not only at the two numbers. The 17.007 says which piece was lost.
:::

::: answer exr:hlo-ten-labels
(a) `NaHC03`, place 5: a number that begins with 0. `Ca(OH2`, place 3: a bracket that is never closed. (b) It is a zero in the place of the letter O. (c) Na 1, H 1, C 3, with 60.031 g/mol.
:::

::: solution exr:hlo-ten-labels
(a) In the fourth label a digit 0 stands behind the C. A count begins with 1 to 9, so something else was expected: a symbol, or the end. In the eighth a bracket opens at place 3, and the text ends before it is closed.

(b) O and 0 lie beside each other on many keyboards, and in many types they look nearly the same. A program that reads letters from a photograph mixes them up as well. The person who typed it read what he wanted to have written.

(c) The kind program takes 03 for 3 and gives it to the carbon: $22.990 + 1.008 + 3 \times 12.011 = 60.031$. The right mass is 84.006, and all three oxygen atoms are gone. No message, and a number that looks like any other.
:::

::: answer exr:hlo-smallest-counterexample
(a) A: `(H)2` with four characters. B: any symbol with two letters, such as `He`. C: any symbol with one letter, such as `C`. (b) For example $\ce{Ca(OH)2}$, $\ce{NaCl}$ and $\ce{H2O}$. (c) In the drawing.
:::

::: solution exr:hlo-smallest-counterexample
(a) The answer for A depends on how you read the wrong rule. If the program looks for the atom that stands directly before the number, it finds only a bracket in `(H)2` and has nothing to multiply. If it goes back to the last atom, `(H)2` comes out right, and you need a second atom in the bracket: `(HO)2` with five characters gives H 1, O 2 in place of H 2, O 2.

For B two characters are enough: `He` becomes H. For C one character is enough. The round over `C` ends before it has begun, and the program finds nothing at all.

(b) A: slaked lime. B: table salt, which becomes N 1, C 1. C: water, which loses its oxygen. Carbon dioxide does not show C, because it ends with a number.

(c) The program believes in one calcium, one oxygen and two hydrogen atoms, 58.093 g/mol. The right drawing has one $\ce{Ca^2+}$ and two $\ce{OH-}$. In the drawing you miss an oxygen at once. The mass by itself looks like a good mass, if you do not know the right one. The powder looks the same, whatever your program says.
:::

## One step further

::: hint exr:hlo-grammar
In (a), replace the leftmost word that can still be replaced. In (c), ask what is waiting while you work inside a bracket.
:::

::: answer exr:hlo-grammar
(a) See the solution. (b) The second line, the first, the first and the third. (c) The saucers on top of each other. (d) Add a third choice to the last line.
:::

::: solution exr:hlo-grammar
(a) Replace one word at a time. In the last two lines we replace two and three words at once, to save room:

```text
formula
group
part part
symbol part
Ca part
Ca ( group ) number
Ca ( part part ) number
Ca ( symbol symbol ) number
Ca ( O H ) 2
```

(b) `Ca()2`: a group has at least one part, so an empty bracket is no part (second line). `·H2O`: a formula begins with a group and not with a dot (first line). `2H2O`: a number in front of a group stands only behind a dot (first line). `Ca(OH·H2O)`: in a bracket stands a group, and a group has no dot (third line).

(c) The saucers. Each time the lines go through the circle once more, one more list lies on the pile. Without the circle one saucer would do.

(d) The new third line is

```text
part    → symbol ⟨number⟩   or   "(" group ")" ⟨number⟩   or   "[" group "]" ⟨number⟩
```

Each choice has its own pair, and so `[Co(NH3]6)Cl3` cannot be built. The three lines say in little room what the six rules do not say: which texts are allowed.
:::

::: hint exr:hlo-share-of-water
The water is what lies between the two masses. In (c), take 100 g of the crystal or one mole of it, and turn the loss into moles of water.
:::

::: answer exr:hlo-share-of-water
(a) 36.08 percent. (b) 51.17 and 55.91 percent. (c) Four of the five. $\ce{CuSO4.H2O}$ is left.
:::

::: solution exr:hlo-share-of-water
(a) Call the program with the whole formula, and then with the part before the dot. Take the difference, divide it by the first number, and multiply by 100. For blue vitriol:
$$ \frac{\qty{249.677}{} - \qty{159.602}{}}{\qty{249.677}{}} \times 100 = \qty{36.08}{}. $$

(b) $(246.466 - 120.361)/246.466 = 0.5117$, and $(322.186 - 142.036)/322.186 = 0.5591$. More than half of these crystals is water, and they look dry.

(c) One mole lost $0.289 \times 249.677 = \qty{72.2}{g}$, and $72.2/18.015 = 4.0$. Four waters have left, and one has stayed: $\ce{CuSO4.H2O}$, with 177.617 g/mol.
:::

::: hint exr:hlo-not-whole
Think of a text in which a digit stands on both sides of the full stop.
:::

::: answer exr:hlo-not-whole
(a) It refuses it at position 3: a number that begins with 0. This is what we decided, and no mistake. (b) `int` now, and `float64` then. (c) 68.493 g/mol. (d) For example `CuSO4.5H2O`.
:::

::: solution exr:hlo-not-whole
(a) The program is made for whole counts. It says so, and that is better than a wrong reading. It is only a mistake if somebody promised you more.

(b) The counts are in boxes of the kind `int`. You need `float64` for them, also in the map.

(c) "*Digits behind a symbol or a closing bracket:* read them all as one number. If a full stop follows and a digit behind it, read these digits as decimals. If there is no digit, the number is 1." The question about a zero at the beginning must change as well: `0.94` is allowed, and `03` is not. The mass is $0.94 \times 55.845 + 15.999 = 68.493$.

(d) `CuSO4.5H2O` can be salt and five waters, or 4.5 oxygen atoms and one water, $\mathrm{CuSO_{4.5}H_2O}$. Both readings keep the rules. So you must decide. Either the full stop is always a decimal point, and for the hydrate you ask for the dot, or numbers with decimals need a sign of their own. We would take the first way.
:::

::: hint exr:hlo-parser-backwards
Take what comes first off the list, and then the rest is one simple step. In (d), draw two molecules with these atoms.
:::

::: answer exr:hlo-parser-backwards
(a) $\ce{C2H4O2}$, $\ce{H8N2O4S}$, $\ce{CaH2O2}$. (c) $\ce{C2H4O2}$. The groups and their order are lost. (d) No.
:::

::: solution exr:hlo-parser-backwards
(a) The first list has carbon, so C and H come first. The two others have no carbon, and all goes by the alphabet: H, N, O, S and Ca, H, O.

(b) One way to say it:

1. If the list has C, write C with its number and take it off the list.
2. If you wrote C and the list has H, write H with its number and take it off.
3. Put the other symbols into the order of the alphabet.
4. Write each with its number.
5. A number 1 is not written.

(c) The parser gives C 2, H 4, O 2, and the way back gives $\ce{C2H4O2}$. The text `CH3COOH` said that three hydrogen atoms are on one carbon and the fourth is on an oxygen. The list of atoms does not know this any more.

(d) No. Acetic acid and methyl formate have the same list, and they smell and boil differently. A table in this order is good for finding a formula and bad for saying what the substance is.
:::

::: hint exr:hlo-four-characters
Each place has its own number of choices, and the choices multiply. Patterns that exclude each other are added.
:::

::: answer exr:hlo-four-characters
(a) 14,776,336. (b) 110,384. (c) 2.1 percent. (d) About 1 in 48.
:::

::: solution exr:hlo-four-characters
(a) $62 \times 62 \times 62 \times 62 = 14{,}776{,}336$.

(b) Four symbols with one letter: $14^4 = 38{,}416$. Two symbols with two letters: $104^2 = 10{,}816$. One with two letters and two with one: $104 \times 14^2 = 20{,}384$, and the long one can stand first, in the middle or last, so $3 \times 20{,}384 = 61{,}152$. Together 110,384.

(c) $310{,}004/14{,}776{,}336 = 0.021$.

(d) The cat has one chance in 48 to type a good formula, if it hits all 62 signs equally often. So the program catches a cat nearly always. A tired person does not type at random. He writes `CaOH2` for `Ca(OH)2` or `CO` for `Co`, and his slips lie close to other good formulas. The program finds the wild mistakes easily, and the likely ones less often.
:::

::: hint exr:hlo-kind-to-everybody
Write down what the program has in its hands after the first step. Which question can nobody answer from that text?
:::

::: answer exr:hlo-kind-to-everybody
(a) `NaCl` and `KOH` come out right, the three others wrong. (b) 216.877 and 117.866. (c) It reads N, then Ac, and gets stuck at L. (d) The size of the letters is gone.
:::

::: solution exr:hlo-kind-to-everybody
(a) `NACL`: NA is sodium and CL is chlorine. `KOH`: KO is no element, so K; then OH is none, so O and H. `CO2` becomes Co 2, two atoms of cobalt. `CACO3` becomes Ca 1, Co 3. `HF` becomes hafnium, one atom.

(b) $40.078 + 3 \times 58.933 = 216.877$ for chalk, and $2 \times 58.933 = 117.866$ for carbon dioxide.

(c) N is an element, so it takes nitrogen. A is none, so it takes `AC`, which is actinium. Then only `L` is left, and there is no such element. So table salt cannot be read at all.

(d) After the first step `CO` and `Co` are the same text. The difference was in the size of the letters, and he threw it away before he asked his first question. No order of questions brings it back. The one change: leave out the first step and keep the letters as they were typed. For `nacl` the program should stop and may ask: "did you mean NaCl?" A person says yes or no. Our own program is more careful still. It names the place and makes no guess here, since it tries only one letter at a time.
:::
