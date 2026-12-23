---
title: Ask your own server
---

A real service is a bad place for a first try. If your program has a mistake, others pay for it. So you try it on a server that belongs to you. It cannot be hurt, and it writes down everything that you do.

## Two windows {#sec:dbs-lab}

**Not yet tested by a person.** We ran both programs, and the outputs on this page come from that run. But nobody has yet sat down with this page and done the steps for us.

**The question.** Your list has nine names: water, salt, table-salt, caffeine, sugar, ice, aspirin, quartz, vinegar. The server is unfriendly on purpose. How many of the nine records will be good at the end? How many questions must your program send for them?

Write both numbers down before you go on: ______ records, ______ questions.

::: figure fig:dbs-lab-windows {fig=f5-12-lab-practice-server width=1}
Two windows on one computer. On the left the server writes one line for each question. On the right your program asks. The network cable can stay out.
:::

:::: lab lab:dbs-your-own-server (Your own server) {kind=data data=F1/cod-1538173-ice}

You need a computer with Go and the folder `examples` of this book. No substance is needed. Until step 7 nothing leaves your computer, and you can switch off the network to be sure. Without a computer, do steps 2, 4, 5 and 6 with the log in @fig:dbs-lab-log. It takes about an hour.

**At home.**

1. Start the server in the first window with `go run ./F5/cmd/12-server`. Look at its address. It must begin with `127.0.0.1`. The server is for this computer only, so do not change that.
2. Read the page of rules in a browser: `http://127.0.0.1:8012/robots.txt`. Which folder is closed for you? How long must you wait between two questions?
3. Write your own program for the list. Begin with the listing of @sec:dbs-two-programs and add one thing after the other: a round over the names, the three digits, the pause, the store. If you do not want to write one, start ours in the second window with `go run ./F5/cmd/12-ask`.
4. Go to the first window and read the log. Each line has the time in seconds, the three digits, the path, and the name of the program that asked. Find the four kinds of waiting, and say why the program waited each time.
5. Look at the records that came. Which of them does `Check` refuse? Test it with a pencil and the masses of Chapter 1.
6. Start your program a second time. Count the new lines in the log. For which names did it ask again, and is that right?

**One question to the world.**

7. Only when steps 1 to 6 went well: read the first page of the Crystallography Open Database in a browser, look for what it says about programs and about the licence, and try the address of its page of rules. If anything there says no, stop here. Else run `go run ./F5/cmd/12-ice` once. It asks for one record and keeps it.
8. Open two pages by hand in a browser: water in PubChem, and water in the NIST Chemistry WebBook. No program for this one. Find the boiling point on each page, and then find out where each number comes from. Write it into the table.

| | PubChem | NIST Chemistry WebBook |
| ---------------- | ---------------- | ---------------- |
| Boiling point, with unit | | |
| Condition (pressure) | | |
| Source of the number | | |
| Date of the source | | |

::::

Two things about these names. We took everyday substances, so that you know them. That does not make them harmless: caffeine and aspirin are poisons in a large amount, and even salt is. And a record in a database is no reason to buy a substance, to taste it, or to mix it with another one.

## Compare {#sec:dbs-lab-compare}

Do your own steps first. This is what our program printed.

```text
water H2O 18.015 g/mol <nil>
salt NaCl 58.44 g/mol <nil>
http://127.0.0.1:8012/record/table-salt: 301: the record moved to /record/salt; correct your list
caffeine C8H10N4O2 194.194 g/mol <nil>
... http://127.0.0.1:8012/record/sugar: too fast, we wait 1s
... http://127.0.0.1:8012/record/sugar: too fast, we wait 2s
sugar C12H22O11 324.297 g/mol sugar: the record says 324.297 g/mol, and the formula C12H22O11 gives 342.297
... http://127.0.0.1:8012/record/ice: too fast, we wait 1s
... http://127.0.0.1:8012/record/ice: too fast, we wait 2s
... http://127.0.0.1:8012/record/ice: too fast, we wait 4s
... http://127.0.0.1:8012/record/ice: too fast, we wait 8s
http://127.0.0.1:8012/record/ice: five times "too fast"; we stop here
http://127.0.0.1:8012/record/aspirin: 200: a page came, and we wanted data
http://127.0.0.1:8012/record/quartz: 500: the service has a fault of its own; try once more tomorrow
http://127.0.0.1:8012/record/vinegar: 404: no such record; is the address right?
http://127.0.0.1:8012/drafts/water: the rules of the place close this address; we do not ask
16 questions went out; the answers are in /tmp/f5-ask-lab
```

::: figure fig:dbs-lab-log {fig=f5-12-lab-log-of-the-server width=1}
The log of the practice server as a graph. The time goes to the right, and each address has its own row. You can see the pause of one second, the slow answer, and the waits that get longer.
:::

And this is the whole log of that run.

```text
the practice server listens at http://127.0.0.1:8012
  0.0 s  200  /robots.txt         ask-lab/1.0
  1.0 s  200  /record/water       ask-lab/1.0
  2.0 s  200  /record/salt        ask-lab/1.0
  3.0 s  301  /record/table-salt  ask-lab/1.0
  4.0 s  200  /record/caffeine    ask-lab/1.0
  8.4 s  429  /record/sugar       ask-lab/1.0
  9.4 s  429  /record/sugar       ask-lab/1.0
 11.4 s  200  /record/sugar       ask-lab/1.0
 12.4 s  429  /record/ice         ask-lab/1.0
 13.5 s  429  /record/ice         ask-lab/1.0
 15.6 s  429  /record/ice         ask-lab/1.0
 19.7 s  429  /record/ice         ask-lab/1.0
 27.9 s  429  /record/ice         ask-lab/1.0
 29.1 s  200  /record/aspirin     ask-lab/1.0
 30.2 s  500  /record/quartz      ask-lab/1.0
 31.2 s  404  /record/vinegar     ask-lab/1.0
```

- **Good records.** Three names of the list passed everything: water, salt and caffeine. The other six did not, and each of them for a reason of its own.
- **Questions.** The program counted 16, and the log has 16 lines. The first one is the page of rules. The closed address `/drafts/water` is not in the log, because the program never asked it.
- **The four kinds of waiting.** One second after each answer, because the rules ask for it. Three seconds for caffeine, because the answer was slow. One and two seconds for sugar, and then the third question worked. One, two, four and eight for ice, and then the program gave up. The times in the log are a little longer than these pauses, for our computer had other work to do.
- **The refusal of `Check`.** The record of sugar came with 200, in good JSON, with a good number and a source. But 324.297 is not the mass of $\ce{C12H22O11}$. Two digits changed places. The three digits of the answer cannot know that.
- **The second run.** In the second run 10 questions went out. The program did not ask again for water, salt, caffeine and sugar, because their answers lay in the store. The page of rules came again, since a rule can change, and so did the old address of salt. The other new lines are the names that had no good answer: five times ice, then aspirin, quartz and vinegar.

Is it right that the sugar with the wrong mass stays in the store? You can argue about this. The store keeps what the service said, and the service did say it. Our program checks it again each time it takes it out. If you prefer, let your program throw away a record that does not pass. Then it asks again tomorrow, and perhaps somebody has mended it. Write down which way you chose.

**What have you found?** The server never told you what kind of program you sent. You read it from the times in the log. Anyone who runs a service can read the same about you.
