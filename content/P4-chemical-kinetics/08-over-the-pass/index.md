---
title: Over the Pass
---

You have a map of some mountains. Thin lines join the places of equal height. There is a valley on the left and a valley on the right, and a long ridge stands between them. Where do you go over?

Nobody walks over a summit without a reason. You look along the ridge for the place where it is lowest. There a way goes up from the left valley and down into the right one. People who live in mountains have a word for this place. They call it a pass.

::: figure fig:pas-opening-map-of-a-pass {fig=p4-08-opening-map-of-a-pass width=1}
A map with two valleys and a ridge. The thin lines join places of equal height, and the numbers are in metres. The thick line is the easiest way from the left valley to the right one. Invented.
:::

Now a harder question. In the left valley a thousand people walk about. They have no map and no plan. Each of them goes now here, now there, and few of them climb high. How many cross into the right valley in the next hour?

You could follow each of the thousand. But there is a second way, and it is much less work. Go up to the pass and sit down there. Count how many people stand on the short flat piece at the top, and see how fast they leave it. This is all that you need. How each of them came up does not matter.

But how can you know how many stand at the top, if you do not go there? The higher the pass, the fewer. The wider the pass, the more. If you can turn these two sentences into numbers, you can stay at home. You compute the traffic from the map.

In 1935 chemists began to do this with molecules. The valley on the left is what you start with, the valley on the right is what you get, and the map comes from quantum mechanics. The result is one short formula that most chemists use every week. It also makes a promise: from the height and the width of a pass it gives the rate of a reaction that nobody has measured. In this chapter you build the formula, use it in both directions, and then look for the places where it breaks.

## Goals

After this chapter you can:

- read a map of energy for three atoms, and find its valleys and its pass;
- count the molecules at the top of the pass, and say where the number $6.2 \times 10^{12}$ per second comes from;
- turn a rate constant into a height and a height into a time, with the right standard state;
- get an enthalpy and an entropy of activation from a table, and say how badly the entropy is known;
- say what the entropy tells about the shape of the pass;
- follow a full count for the reaction $\ce{H + H2}$, factor by factor;
- name the assumptions, and say what happens when one of them breaks.

## Are you ready?

1. A step has an activation energy of 60 kJ/mol. Which share of the molecules has at least this energy at 25 °C? Is it nearer to one in a thousand or to one in ten thousand million?
2. The Gibbs energy of a reaction is $\Delta_\mathrm{r}G^\circ = \qty{5.7}{kJ/mol}$ at 25 °C. How large is its equilibrium constant?
3. The enthalpy of a change is $\qty{50}{kJ/mol}$ and its entropy is $\qty{+100}{J/(K.mol)}$. What is its Gibbs energy at 300 K?

The answers are these. In question 1 the share is $\mathrm{e}^{-60/2.479} = 3 \times 10^{-11}$, nearer to one in ten thousand million (@eq:fas-fraction-above in P2). In question 2 it is $K = \mathrm{e}^{-5.7/2.479} = 0.10$ (@eq:far-gibbs-constant in P2). In question 3 it is $50 - 300 \times 0.100 = 20$ kJ/mol. If question 2 was hard, read @der:far-k-gibbs first. This chapter uses it as its main tool.

## Predict

Two reactions of one molecule each go over a hill of 90 kJ/mol, at the same temperature. One of them is ten times as fast as the other. Is this possible? Write down yes or no, and one sentence with your reason. @sec:pas-same-height comes back to it, and the right answer begins with another question.
