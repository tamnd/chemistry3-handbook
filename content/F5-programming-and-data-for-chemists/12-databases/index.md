---
title: Databases
---

::: figure fig:dbs-opening {fig=f5-12-opening-two-numbers width=1}
Two numbers for one jar of water, and the back of an envelope. The sum for the upper number is 105. Which digit should stand at its end?
:::

A colleague sends you a list of substances. In the line of water stands the number 7732-81-5. It looks like every other CAS number: some digits, a hyphen, two digits, a hyphen, one digit. You have no computer with you, no book and no telephone. You have an envelope and a pencil. After half a minute you know that no substance in the world has this number.

How can you know that? Nobody has all the numbers in the head. There are more than 300 million of them [@cas2026]. And yet the number itself told you, because somebody built an alarm into it. Two digits changed places on the way from a page to a keyboard, and the last digit does not agree any more.

Now turn the question round. The next number in the list has a last digit that agrees. Is it right? You do not know. You only know that this alarm did not ring. Behind each number in each database there was a person who read something, typed something, and perhaps was tired.

::: figure fig:dbs-three-views {fig=f5-12-three-views-record width=1}
Table salt three times: the jar, a piece of the crystal, and the record that a program gets. Only the jar is salt. The record is what somebody said about it.
:::

In this chapter your program leaves the house for the first time. Until now it read files that lay beside it. Here it puts a question to another program and gets an answer. The other program will first be one on your own computer, a small practice server that you start yourself. It has bad habits on purpose. When your program can live with it, you send it out for one real question, about one crystal of ice. And each time an answer comes back, you ask three things. Who says so? Can I check it? What would I have seen if it were wrong?

As before, you can follow everything without a computer. All outputs are printed on the page.

## Goals

After this chapter you can:

- read a record and say who claims what, from which source, and since when;
- write a program that asks a service, and that understands "not found", "moved" and "too fast";
- read the rules of a place first, ask slowly, and never ask the same thing twice;
- find a wrong number with a sum, with a law, or with a second source;
- join two lists by a key, and count what was lost.

## Are you ready?

1. What do the three parts of a CAS number look like, and which of them is the check digit?
2. Which says more about the structure of a molecule: its CAS number or its InChIKey?
3. How do you get a density from a mass and a volume? What is the density of 18.0 g of water in 18.1 mL?
4. A program reads a table from a file. It finds a line with two columns in place of three. What should it do?

Here are the answers. In question 1 there are two to seven digits, then two, then one, and the last one is the check digit (@def:smi-cas-number). In question 2 it is the InChIKey, because a program works it out from the structure. The CAS number is a number from a register and says nothing about bonds (@sec:smi-cas). In question 3 you divide, $18.0 / 18.1 = \qty{0.994}{g/mL}$. In question 4 it should stop, name the line, and say what it expected. It should not guess. That was the rule for all messages in Chapter 1 (@sec:hlo-messages).

## Predict

A program has a small mistake. It should fetch one record from a public service and stop. But the line with "stop" is missing, so it asks for the same record again and again. Each answer takes a tenth of a second. How many questions does it send while its owner has lunch for an hour? Write down a guess before you count. Then think of the person at the other end who looks at the log. The count comes in @ex:dbs-loop.
