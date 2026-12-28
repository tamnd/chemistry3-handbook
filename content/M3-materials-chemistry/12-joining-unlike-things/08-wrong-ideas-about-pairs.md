---
title: Wrong ideas about pairs
---

We know of no study with learners that we could read in full on these ideas. The three below are our own reading of what goes wrong.

::: misconception mis:ply-average (A pair has the mean of its partners)
**The idea.** "Half steel, half plastic: that is half as stiff as steel."

**Why it feels right.** It works for so many things. Half hot water and half cold water give lukewarm water. The mass of a pair *is* the sum of its parts.

**What is wrong.** The mass asks only how much of each is there. The stiffness asks also *where*. If both partners reach through along the pull, the mean is right, as the upper limit. In a row the same two give a value that is next to the soft one. For toughness there is no mean at all: the pair can beat both (@sec:ply-weak-wall).

**A test.** Lay a rubber band and a string side by side, and think of a pull at both. Then tie them one behind the other in your mind. Do both pairs get longer by the same amount?
:::

::: figure fig:ply-error-average {fig=m3-12-error-average width=1}
The mean beside the two limits, for carbon threads in resin. The dots are measured parts of @lab:ply-between-two-lines.
:::

In the picture the mean *is* the upper line. One dot lies on it, because we computed the modulus of the thread from this part. The two others do not. Somebody who computes with the mean for a pull across the threads gets a number that is 13 times too large.

::: misconception mis:ply-stronger-glue (The stronger the glue, the tougher the part)
**The idea.** "The threads must never slip. The better they hold, the more the part can take."

**Why it feels right.** A chair with loose joints is a bad chair. And with a poor face the threads do slip out too soon.

**What is wrong.** Strong and tough are not the same. When no thread can slip, a crack cuts straight through all of them. It pays only for new faces, and those are cheap. When the threads slip a little, each one rubs on its whole way out of the hole (@sec:ply-too-good).

**A test.** Look at @fig:ply-too-strong again. Go to the right from the peak. The face gets better and better. What does the price of the crack do?
:::

::: misconception mis:ply-steel-in-concrete (The steel makes the concrete stiffer)
**The idea.** "Steel is far stiffer than concrete. So they put it in to make the beam stiffer."

**Why it feels right.** By the upper limit each bit of steel does add something.

**What is wrong.** Compute how much. Concrete has about 30 GPa and steel 200 [@wikipediayoungsmodulus2026]. With two percent of steel along the pull the limit is $0.02 \times 200 + 0.98 \times 30 = \qty{33}{GPa}$. That is one ninth more, and nobody would do all the work for it. The steel has another job. Concrete cracks at a small pull. Then the steel goes on holding across the crack (@sec:ply-threads-that-hold), and the beam does not come down.

**A test.** In a beam on two walls the steel lies near the lower side. If it were there for stiffness, it could lie above as well. Which side is pulled when somebody stands on the beam?
:::

*What do the three have in common?* All look at a pair and ask "how much of what?" The better question is "who does what, and where?"
