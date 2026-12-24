---
title: Eight green lamps
---

You test what already works. Nearly everybody does. You write a program for formulas, you type water, it is right, and you feel good. The feeling is honest, but water was the one formula that could not go wrong.

## What a test is {#sec:tst-what}

You have done tests since the first page of this volume. You knew that water has 18.015 g/mol, the program said 18.015, and you compared. A test in a program has the same three parts, and the third one is done by the machine.

::: definition def:tst-unit-test (Unit test) {lean="none: a definition, with nothing to prove"}
A **unit test** is a small program that gives one part of another program an input, compares what comes out with an answer that is known from elsewhere, and speaks up when the two differ.
:::

The words "from elsewhere" carry the weight. If you run the parser, copy its answer and call it the wanted answer, you have tested that the program says today what it said yesterday. That can be useful. But it does not tell you that the answer is right. For our formulas "elsewhere" is a pencil: a person counts the atoms.

Many tools show the result as a lamp. It is *green* if the two answers agree and *red* if they do not. We shall speak of lamps too, although on most screens they are only words.

In Go a test lives in a file of its own, a *test file*, whose name ends in `_test.go`. The tool finds each function in it whose name begins with `Test`. Here is the test for water:

```go file=examples/F5/hunt/right/parser_test.go region=water
func TestWater(t *testing.T) {
    atoms, err := Parse("H2O")
    if err != nil || atoms["H"] != 2 || atoms["O"] != 1 {
        t.Errorf("H2O: got %v and %v, want 2 H and 1 O", atoms, err)
    }
}
```

The function gets a helper with the name `t` from the tool. The star in `*testing.T` means that the test and the tool talk to the same helper, and not to a copy of it. The third line asks three things: was there an error, are there other than two H, is there other than one O? If one of them is so, `t.Errorf` writes a sentence and turns the lamp red. The whole program is in the folder `examples/F5/hunt` of the repository of this book. You run all its tests with one line:

```text
$ go test ./F5/hunt/right
ok      github.com/tamnd/chemistry3-handbook/examples/F5/hunt/right
```

The right parser is green. So is each of the eight copies.

## A table of tests and mistakes {#sec:tst-table}

Let us open the eight copies and write down what is wrong in each. We number the mistakes and do not say yet which letter has which.

1. Only the first letter of a symbol is read.
2. Only the last digit of a number is read.
3. The number behind a bracket is ignored.
4. The number behind a bracket counts for the last atom only.
5. When an element comes a second time in the same piece, the new count replaces the old one. A bracket is a piece of its own, and so is what stands behind the dot.
6. The number in front of the water of a hydrate is ignored.
7. What the program does not know, it skips.
8. Nobody asks at the end whether a bracket is still open.

None of them is silly. Each is a line that a tired person could write.

::: example ex:tst-which-catches (Which test shows which mistake?)
Take $\ce{Ca(OH)2}$ and go down the list with a pencil. The right answer is Ca 1, O 2, H 2.

*Mistake 1:* `Ca` is read as `C`, so the list has carbon. The lamp is red. *Mistake 2:* the only number is 2, and it has one digit. Green. *Mistake 3:* the 2 is ignored, and we get Ca 1, O 1, H 1. Red. *Mistake 4:* the 2 counts for H only: Ca 1, O 1, H 2. Red. *Mistake 5:* no element comes twice. Green. *Mistakes 6, 7, 8:* no dot, nothing unknown, and the bracket is closed. Green.

So this one formula shows three mistakes of eight. Now do the same for water. You find eight times green.
:::

With nine inputs and eight mistakes that makes 72 questions. We went through them with the programs, and @fig:tst-against has the answers.

::: figure fig:tst-against {fig=f5-02-tests-against-bugs width=1}
Nine tests against eight mistakes. A cross is a red lamp. The last two inputs are no formulas, and the test asks for an error.
:::

Read the table in two directions. A line tells you what one test can see. The line of water is empty. A column tells you who can see one mistake. The columns 2, 5, 6, 7 and 8 have one cross each. So five tests are needed in any case: sugar, acetic acid, blue vitriol, `Water` and `Ca(OH2`. They leave the mistakes 3 and 4. One more formula with a bracket and a number behind it shows both. That makes six, and with fewer than six of these nine inputs it cannot be done.

Notice also what the two last inputs are. `Water` is no formula, and neither is `Ca(OH2`. The wanted answer is a refusal. The copy that skips what it does not know takes `Water`, finds no element in it, and prints a mass of 0.000 g/mol, without a word. Only a bad input can show that.

::: figure fig:tst-pick {fig=f5-02-pick-your-tests width=1 interactive=pick-your-tests}
Three tests are chosen, and four mistakes get through. On the site you choose the tests yourself. Can you find a set of six that lets nothing through?
:::

## How to choose {#sec:tst-choose}

We found the six because we had the list of mistakes. Nobody gives you such a list for your own program. What you do have is the rules of the program, and each rule can be broken. So go through the rules, and ask at each of them: which input would come out wrong, if this rule were broken?

::: algorithm alg:tst-choose (Choosing tests)
1. *One test for each rule:* an input that needs this rule, and as little else as possible.
2. *One at each edge:* the smallest input, the largest, the first and the last place, the digits 0 and 9.
3. *One bad input for each message* that the program can give.
4. Write down the wanted answer before you run the program.
5. Keep every test that was ever red. Its mistake may come back.
:::

Look at the line of $\ce{Al2(SO4)3}$ in @fig:tst-against once more. It shows the same three mistakes as the line of $\ce{Ca(OH)2}$. Which one would you keep? The shorter one, and @fig:tst-smallest gives the reason. When a lamp is red, somebody must find out why. A long formula has many places where it could have gone wrong. The shortest one that is still red points with a finger.

::: figure fig:tst-smallest {fig=f5-02-smallest-input width=1}
A red lamp, and the input made shorter as long as it stays red. The parser does not mind that the third text is no formula of a substance.
:::

You can use this when you did not choose the input at all. A colleague sends you a line of ninety characters that comes out wrong. Cut it in half. Is one half still red? Cut again. After a few steps you have an input that you can follow with a pencil.

## Many cases, one loop {#sec:tst-cases}

Six tests as six functions would be six times the same lines. So we put the cases into a table and write the comparison once (@fig:tst-cases).

::: figure fig:tst-cases {fig=f5-02-table-of-cases width=1}
Data above, one round below. A new test costs one line.
:::

For a line of this table we need a box with two parts: a text and a list. Go calls such a box a `struct`. You write down the names and the kinds of its parts, and later you ask for a part with a dot, as in `c.text`:

```go file=examples/F5/hunt/right/parser_test.go region=table
func TestAtoms(t *testing.T) {
    cases := []struct {
        text string
        want map[string]int
    }{
        {"C12H22O11", map[string]int{"C": 12, "H": 22, "O": 11}},
        {"Ca(OH)2", map[string]int{"Ca": 1, "O": 2, "H": 2}},
        {"CH3COOH", map[string]int{"C": 2, "H": 4, "O": 2}},
        {"CuSO4·5H2O", map[string]int{"Cu": 1, "S": 1, "O": 9, "H": 10}},
    }
    for _, c := range cases {
        atoms, err := Parse(c.text)
        if err != nil || fmt.Sprint(atoms) != fmt.Sprint(c.want) {
            t.Errorf("%s: got %v and %v, want %v", c.text, atoms, err, c.want)
        }
    }
}
```

The first half is data. You could show it to a chemist who has never seen a program, and she could check it. The second half goes through the lines. Two maps cannot be compared with `!=`, so we let `fmt.Sprint` make a text of each. It writes the elements in the order of the alphabet, and equal lists give equal texts.

The two bad inputs get a round of their own. Here an *absent* error turns the lamp red:

```go file=examples/F5/hunt/right/parser_test.go region=bad
func TestBad(t *testing.T) {
    for _, text := range []string{"Water", "Ca(OH2"} {
        atoms, err := Parse(text)
        if err == nil {
            t.Errorf("%s: got %v, want an error", text, atoms)
        }
    }
}
```

What should stand in the sentence of a red lamp? In @sec:hlo-messages we asked the parser to say what it found, where, and what it expected. A test owes you the same. "Test failed" sends you back to the beginning. The good line in @fig:tst-red-lamp nearly tells you which rule to look at.

::: figure fig:tst-red-lamp {fig=f5-02-red-lamp-text width=1}
Two lines from the same red lamp. The good one has the input, what came and what was wanted, and you see the difference with one look.
:::

## What green means {#sec:tst-green}

::: law law:tst-green-is-weak (A green lamp is weak) {evidence=lab:tst-hunt-eight-bugs lean="none: a rule about what a comparison can tell, shown on eight programs"}
A green test shows that the program is right for this input, as far as the test compares. It shows nothing about an input that takes another way through the program. A red test shows that something is wrong: the program, or the wanted answer.
:::

It is a strange kind of knowledge, and you know it from the laboratory. One black swan ends the sentence "all swans are white", and a thousand white ones do not prove it. So a test earns its place by the red lamp that it could show. Before you write one, ask what would have to be broken to turn it red. If you find nothing, it is a second glass of water.

And do not forget the end of the law. Sometimes the person with the pencil is wrong. When a lamp is red, count again before you change the program.

::: figure fig:tst-check-which {fig=f5-02-check-which-test width=1}
For the check: a ninth copy with a ninth mistake, and four tests to choose from.
:::

::: check chk:eight-green-lamps
1. The copy in @fig:tst-check-which adds the two digits of a number. Which of the four tests turns red, and what does it get?
2. Which of the eight mistakes would `NaCl` show, and which would `C6H12O6` show?
3. A friend tests a program that changes grams into moles. His only test is: 0 g gives 0 mol. Name two mistakes that this test cannot see.
4. A lamp is red for `Al2(SO4)3`. The program got O 12, and the friend had written O 7. Who is wrong, and how did he get the 7?
:::
