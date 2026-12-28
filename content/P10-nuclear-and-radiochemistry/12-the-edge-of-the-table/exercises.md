---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. Everything here happens on paper. Where a problem names no source, its numbers are invented.

Useful numbers: $R$ is 8.314 J/(mol K). $RT$ is 2.446 kJ/mol at 21 °C and 2.479 at 25 °C. One swing of an atom on a wall takes $10^{-13}$ s, if nothing else is said. The time in the gas between two touches is $1.4 \times 10^{-5}$ s in our channel at 21 °C.

## First steps

::: exercise exr:edg-five-seconds {level=1 kind=computation}
Flerovium-289 has a half-life of 2.4 s.

1. How large is the chance that an atom lives for 5 s?
2. How many of 20 atoms do you expect to be there after 5 s?
3. The same for flerovium-288, with 0.64 s.
4. An atom of flerovium-289 has been in the channel for 5 s and is still there. How large is the chance that it lives for another 5 s?
:::

::: exercise exr:edg-lead-factor {level=1 kind=computation}
Use @eq:edg-first-guess.

1. Compute $v/c$ and the factor for lead (82), and check your result in @fig:edg-speed.
2. By how many percent does the innermost cloud shrink? Compare with flerovium.
3. For which element is the first electron as fast as half the speed of light?
4. Which electrons of lead may you *not* treat with this formula?
:::

::: exercise exr:edg-none-or-one {level=1 kind=computation}
From earlier runs a group expects three atoms in the next run.

1. How large is the chance to see none? One? None or one?
2. How large is the chance to see at least one?
3. How many atoms must they expect, so that a run without any atom happens in only one of 100 cases?
:::

::: exercise exr:edg-four-in-a-channel {level=1 kind=context views=true}
**Four signs in a channel.** @fig:edg-problem-channels shows two channels. The upper one begins with quartz glass and goes on with gold. The lower one has gold from the start. Both get cold at the end. The four signs stand for lead, mercury, radon and flerovium.

1. Which sign is which element? Give one reason for each.
2. In the lower channel two signs cannot be told apart. Which ones, and what does the quartz add?
3. Say it in three ways, for one atom of mercury: what one *sees* in the experiment, what the *atom* does on the wall, and which *number* says so.
:::

::: figure fig:edg-problem-channels {fig=p10-12-problem-two-channels width=1}
For the problem with four signs. Two channels and a few atoms of four elements. Invented places, with the pattern of the real ones.
:::

## Two ideas at once

::: exercise exr:edg-one-second {level=2 kind=computation}
An atom sits on one place for one second on average.

1. How strong is its hold at 25 °C?
2. And if one swing takes $10^{-12}$ s?
3. The same hold as in question 1, but at 100 °C: how long does the atom sit there now?
4. At which temperature would an atom with a hold of 35 kJ/mol sit for one second?
:::

::: exercise exr:edg-a-wrong-energy {level=2 kind=data}
**Four pairs of clicks.** A counter for flerovium reports four pairs. The energy of the first click should lie between 9.4 and 10.4 MeV. The second click may come from the same counter or from a later one.

| Pair | First click | At counter | Second click | At counter | After |
| --- | ---: | ---: | --- | ---: | ---: |
| A | 9.75 MeV | 11 | split | 11 | 0.3 s |
| B | 8.10 MeV | 40 | split | 40 | 0.2 s |
| C | 9.80 MeV | 30 | split | 6 | 0.4 s |
| D | 9.90 MeV | 5 | alpha, 9.2 MeV | 19 | 45 s |

1. Which pairs would you accept? Give the reason for each one that you refuse.
2. Which isotope was it in the accepted pairs? (The daughter of 288 lives for 0.11 s and splits, the one of 289 has 33 s.)
3. Somebody wants to accept pair B, "because we have so few atoms". What do you answer?
4. A stray click of the right energy comes in this counter once in 1000 s. A split is seen for about once in 10,000 s by chance. How likely is it that a stray first click is followed by a stray split within one second?
:::

::: exercise exr:edg-seen-and-there {level=2 kind=estimation}
**The book of nuclei.** A group sees 8 atoms of flerovium-288. How many arrived at the door?

Our guesses: from the door to the channel an atom needs 0.4 s. Of the atoms that decay in the channel, 80 percent send their alpha particle into a counter and not into a gap. Of these, 70 percent have a next step that is seen as well.

1. Which share is alive when it reaches the channel?
2. How many atoms were at the door?
3. Write the book: atoms at the door, decayed on the way, decayed unseen, seen without a next step, seen with it. The sum must be right.
4. Which of the three shares would you try to raise first, and how?
:::

::: exercise exr:edg-hold-and-life {level=2 kind=derivation}
**As long as it lives.** At some hold the atom stays on its first place about as long as it lives.

1. Set $\tau_\mathrm{w}$ equal to the mean life $\tau$ of the atom and solve @eq:edg-time-on-a-wall for the hold.
2. Compute it at 21 °C for flerovium-288 and for flerovium-289.
3. Compare with @fig:edg-time-on-wall: where do you find your two values?
4. What does the channel tell you about two elements that both have a stronger hold than this?
5. The gas in the channel may be warmed. In which direction does your limit move?
:::

::: exercise exr:edg-metal-or-gas {level=2 kind=data views=true}
**One sentence, please.** A newspaper asks you for one sentence on flerovium, "metal or noble gas?"

1. Write down what the three places of lead, mercury and radon say, one line for each.
2. Add the line for flerovium, from @fig:edg-five-and-three.
3. Write the sentence. It must hold for the eight atoms, it must have no more than 30 words, and it must not contain the word "certainly".
4. The editor makes a headline of it: "New element is a noble gas". What do you ask him to change?
5. Which part of your sentence speaks of what was *seen*, which of the *atoms*, and which of a *number*?
:::

::: exercise exr:edg-can-one-buy-it {level=2 kind=context}
"Scientists have made element 114, so sooner or later one can buy it."

1. What does "made" mean here, in atoms and in seconds?
2. A shop would need a piece of a milligram. How many atoms is this? How long would it take with one atom in a week?
3. Suppose somebody had the milligram now. How much is left after a minute, with a half-life of 2.4 s?
4. Write a better sentence.
:::

## Take your time

::: exercise exr:edg-how-many-atoms {level=3 kind=derivation}
**How many are enough?** One theory says that half of all flerovium atoms stay in the warm half. Another one says 80 percent.

1. A count of $n$ atoms with the true share $p$ has a spread of $\sqrt{p(1-p)/n}$ in the share. Compute it for both theories with $n = 8$.
2. Draw both theories as a dot with a bar of two spreads to each side. Do the bars overlap?
3. Find the $n$ from which on they no longer overlap.
4. Compare with @fig:edg-what-eight-allow. At two atoms in a week, how long does it take?
5. The theories say 0.5 and 0.6 in place of 0.5 and 0.8. What happens to $n$?
:::

::: exercise exr:edg-who-was-first {level=3 kind=context}
**Who was first?** @fig:edg-new-elements has a year for the atoms and a year for the name.

1. For which element is the distance largest, and for which is it smallest among those after 109?
2. Element 113 was reported by one team in 2003 and by another one in 2004. In 2015 the board gave it to the second team [@wikipedianihonium2026]. Name two things that a board has to weigh, apart from the date.
3. A chain of decays can end in a nucleus that everybody knows, or in one that nobody has seen before. Why does the first kind help a claim so much?
4. For element 104 there were two claims and two names for almost 30 years. Who had an advantage from the quarrel, and who had a loss?
5. Write three rules for a board that you would find fair to a small laboratory.
:::

::: exercise exr:edg-where-the-guess-fails {level=3 kind=derivation}
**The end of a formula.** The first guess says $v/c = Z/137$.

1. Compute the factor for $Z$ = 120, 130 and 136.
2. Show that near 137 the factor is about $\sqrt{137/(2d)}$, with $d = 137 - Z$. Test it with $d = 1$.
3. A friend says: "At 137 the electron would have to be faster than light. So there can be no element 138." Find the hidden assumption.
4. The nucleus is no point. Its radius is about $1.2\ \mathrm{fm} \times M^{1/3}$. Compute it for $M = 350$. What does an electron feel when it is inside?
5. What ends the table earlier than this formula, by all that you have read in the first section?
:::

::: exercise exr:edg-all-of-it {level=3 kind=estimation}
**All the flerovium that anybody ever saw.** The eight atoms of @fig:edg-opening are not all: other groups have seen flerovium too, often as the daughter of a heavier element.

1. Guess how many atoms have been seen since 1998. Write down how you came to the number, and a lower and an upper limit.
2. Compute their mass in grams, with 289 g/mol.
3. A bacterium weighs about $10^{-12}$ g. Compare.
4. How many atoms were there at one and the same moment, most of the time?
5. Which of your three numbers in question 1 changes the answer to question 3 in a way that matters?
:::

::: exercise exr:edg-two-theories {level=3 kind=data}
**Two theories and eight atoms.** Theory K says: half of the atoms stay in the warm half. Theory L says: 90 percent.

1. How likely are five of eight by theory K, and by theory L?
2. How many times better does K fit? Is L dead?
3. Two more atoms come, and both stay in the warm half. How large is the ratio now?
4. How often would theory K, if it is right, give a result that fits L better? Try all counts from 0 to 8.
5. Before the run you thought L was four times as likely as K. What do you think after the eight atoms?
:::
