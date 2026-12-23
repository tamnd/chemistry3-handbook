---
title: Ask a small server
---

A dog that waits at the door, a waiter who stands beside the kitchen, a librarian behind the desk: they do nothing until somebody asks. A *server* is a program of this kind. It waits, answers one question, and waits again. In this section you start one, and you write the program that asks it.

## Two programs on one computer {#sec:dbs-two-programs}

You need two windows. In the first one you start the practice server.

```text
$ go run ./F5/cmd/12-server
the practice server listens at http://127.0.0.1:8012
```

Then nothing happens. That is right. It waits. The window belongs to it until you stop it with the keys Ctrl and C.

The address says where it is. Every computer calls itself 127.0.0.1, so this server can be asked only by programs on the same machine. No question leaves the house, and nobody outside can come in. The 8012 is the number of a door, because many servers can live on one computer. @fig:dbs-address has the names of all parts.

::: figure fig:dbs-address {fig=f5-12-address-in-parts width=1}
The parts of an address. The first part names the language of the question, then come the computer and the door. The rest is a path, as in a tree of folders.
:::

And this is all that goes over the line, in @fig:dbs-question.

::: figure fig:dbs-question {fig=f5-12-question-and-answer width=1}
One question and one answer. The program that asks sends a line and its name. The answer has a line with three digits, a line about the kind of the text, and the text itself.
:::

Both sides send plain text. The rules for it are called HTTP, and each page that you open in a browser comes in the same way. What the practice server offers is not a page for the eyes, however. It has a list of questions that a *program* may send.

::: definition def:dbs-api (Application programming interface) {lean="none: a definition, with nothing to prove"}
An **application programming interface**, for short an API, is the list of questions that one program may put to another, together with the form of the answers.
:::

The practice server has a small one: write `/record/` and a name, and you get a record. That is all. Now the program in the second window.

```go file=examples/F5/cmd/12-first/main.go region=first
func main() {
    reply, err := http.Get("http://127.0.0.1:8012/record/water")
    if err != nil {
        fmt.Println("no answer:", err)
        return
    }
    answer, err := io.ReadAll(reply.Body)
    reply.Body.Close()
    fmt.Println(reply.Status, err)
    fmt.Println(string(answer))
}
```

Read it with your finger on @fig:dbs-question. `http.Get` sends the question and waits for the answer. The package `net/http` belongs to Go, and it does the talking. If no server is there, you get an error. `reply` has the three parts of the answer. `io.ReadAll` reads the text to its end, and `Close` hangs up. The line with `reply.Status` prints the three digits, and behind them the error of the reading, which is `<nil>` when there was none.

```text
$ go run ./F5/cmd/12-first
200 OK <nil>
{"number": "7732-18-5", "name": "water",
 "formula": "H2O", "mass": 18.015, "unit": "g/mol",
 "source": "computed in Chapter 1",
 "date": "2026-12-24", "licence": "CC BY 4.0"}
```

*Break it.* Stop the server and ask again.

```text
no answer: Get "http://127.0.0.1:8012/record/water": dial tcp 127.0.0.1:8012: connect: connection refused
```

"Connection refused" sounds rude. It only means that nobody opened the door with this number. When you see it, first look whether the server is running.

## Three digits {#sec:dbs-status}

The 200 is the most useful part of the answer, and beginners often skip it. It says how it went. The first of the three digits tells you the family.

::: figure fig:dbs-status {fig=f5-12-status-three-digits width=1}
Five answers that you will meet, and what a good program does with each of them.
:::

Think of the desk of a library. "Here you are" is 200. "The book moved to room 7, please correct your list" is 301. "We never had this book" is 404. "Please, one after the other!" is 429. "The lift is broken" is 500. You would not do the same thing five times, and your program should not either. With 404 there is no point in asking again. With 429 you wait. With 500 it is not your fault, and it does not help to knock harder.

The number 429 is the youngest of the five. It was added in 2012 for exactly this: a program sent too many questions in a short time [@rfc6585].

The function `meaning` turns the digits into a sentence. The box `got` holds the parts of the answer that we need: the digits, the kind of the text, and perhaps a new address or a time to wait.

```go file=examples/F5/ask/ask.go region=meaning
// meaning turns the three digits into a sentence, or into nil when all is well.
func meaning(address string, got reply) error {
    say := ""
    switch {
    case got.status == 200 && strings.HasPrefix(got.kind, "text/html"):
        say = "a page came, and we wanted data"
    case got.status == 200:
        return nil
    case got.status >= 300 && got.status < 400:
        say = "the record moved to " + got.moved + "; correct your list"
    case got.status == 404:
        say = "no such record; is the address right?"
    case got.status == 429 && got.wait == "":
        return tooFast
    case got.status == 429:
        say = "too fast; come back after " + got.wait
    case got.status >= 500:
        say = "the service has a fault of its own; try once more tomorrow"
    default:
        say = "the service says no; we do not ask again"
    }
    return fmt.Errorf("%s: %d: %s", address, got.status, say)
}
```

A `switch` goes from the top down and takes the first line that fits. For 200 the function gives `nil`, which means that all is well. For 429 it gives a special error with the name `tooFast`, because another function will do something about it in the next section. Everything that it does not know ends in the last line: *the service says no; we do not ask again.* An unknown answer is treated as a no and never as a yes.

::: figure fig:dbs-check-status {fig=f5-12-check-status width=1}
For question 2 of the check below. Four answers came back. What does the program do with each?
:::

## An answer in boxes {#sec:dbs-json}

The text of the record had brackets, quotation marks and colons. This way to write is called JSON. A name stands on the left of each colon and its value on the right. A text has quotation marks, and a number has none.

::: figure fig:dbs-json {fig=f5-12-answer-as-text width=1}
A record in JSON, and the box in the program that each line goes into. The order of the lines does not matter. The names do.
:::

You could cut this text with the tools of Chapter 1. But others did it already, and well. The package `encoding/json` takes a text and fills a `struct`, which is a box with named drawers, as in Chapter 2.

```go file=examples/F5/ask/record.go region=record
// Record is one record of the practice server.
type Record struct {
    Number, Name, Formula string
    Mass                  float64 // the molar mass
    Unit                  string
    Source, Date, Licence string
}

// Read turns the text of an answer into a record.
func Read(answer []byte) (Record, error) {
    var r Record
    err := json.Unmarshal(answer, &r)
    if err != nil {
        return r, fmt.Errorf("expected a record in JSON, and the answer begins with %q",
            first(answer))
    }
    return r, nil
}
```

`json.Unmarshal` puts each value into the drawer of the same name. The sign `&` before the `r` means: fill *this* box, and not a copy of it. If the text is not JSON at all, there is an error, and our sentence shows how the text begins. The first characters nearly always tell you what came in its place.

::: example ex:dbs-empty-drawer (The drawer that stayed empty)
Somebody at the service has a bad day and writes `"mas": 18.015` in place of `"mass"`. What does your program get?

No error comes. The package finds a name that it does not know, leaves it out, and goes on. The drawer `Mass` was never filled, and in Go an empty drawer for a number holds 0. So your program now believes that a mole of water has the mass 0 g.

A zero that means "nobody told me" looks just like a zero that somebody measured. So the program checks before it believes.
:::

The check needs no second source. It uses what must fit together inside one record: a source must be there, the unit must be the one we expect, the last digit must agree, and the mass must be the one that the formula gives.

```go file=examples/F5/ask/record.go region=check
// Check looks at a record in three ways that need no second source.
func (r Record) Check() error {
    if r.Source == "" || r.Unit != "g/mol" {
        return fmt.Errorf("%s: source %q and unit %q; expected a source and g/mol",
            r.Name, r.Source, r.Unit)
    }
    err := CheckNumber(r.Number)
    if err != nil {
        return err
    }
    atoms, err := formula.Parse(r.Formula)
    if err != nil {
        return err
    }
    mass, err := formula.Mass(atoms)
    if err == nil && math.Abs(mass-r.Mass) > 0.01 {
        err = fmt.Errorf("%s: the record says %.3f g/mol, and the formula %s gives %.3f",
            r.Name, r.Mass, r.Formula, mass)
    }
    return err
}
```

Here the work of Chapter 1 comes back. `formula.Parse` and `formula.Mass` know that $\ce{H2O}$ gives 18.015. For the record with the empty drawer, the program says:

```text
water: the record says 0.000 g/mol, and the formula H2O gives 18.015
```

## Inside the server {#sec:dbs-small-server}

From the outside you cannot guess how a server works. From the inside it is one `switch`. This is the heart of the practice server. A path comes in, and three digits and a text go out.

::: figure fig:dbs-small-server {fig=f5-12-small-server width=1}
What the practice server does with a path. Two answers are good at once, one moved, one comes late, one comes on the third try, and the rest go wrong in four different ways.
:::

```go file=examples/F5/ask/practice.go region=practice
// answer gives the three digits and the text for one path.
func (p *Practice) answer(path string) (int, string) {
    p.asked[path]++
    switch path {
    case "/robots.txt":
        return 200, rules
    case "/record/water", "/record/salt":
        return 200, records[path]
    case "/record/table-salt": // the address of last year
        return 301, "/record/salt"
    case "/record/caffeine": // an answer that takes its time
        time.Sleep(p.Slow)
        return 200, records[path]
    case "/record/sugar": // the first two questions come at a bad moment
        if p.asked[path] < 3 {
            return 429, "too fast"
        }
        return 200, records[path]
    case "/record/ice": // too fast, whatever you do
        return 429, "too fast"
    case "/record/aspirin": // a page, and no record
        return 200, apology
    case "/record/quartz":
        return 500, "something broke in here"
    }
    return 404, "no such record"
}
```

`p.asked` is a map that counts how often each path was asked. The records are texts that lie ready. Around this heart there are some lines that write the log and send off the answer. We do not show them.

Do you see how unfriendly it is? Caffeine takes three seconds. Sugar says "too fast" twice, and gives its record on the third question. Ice says "too fast" for ever. Quartz is broken. And aspirin is the worst of all, because it says 200.

## A page and no record {#sec:dbs-page}

Ask the practice server for aspirin and look only at the three digits. They say that all is well. Then look at the text.

::: figure fig:dbs-apology {fig=f5-12-answer-that-is-a-page width=1}
Both answers begin with 200. The left one is a record. The right one is a page for people, with an apology in it.
:::

This happens often in the real world. A service is asleep, or it wants you to log in, or it moved. It sends a friendly page for human eyes, and the three digits say 200, because the *page* came without a fault. A program that trusts the digits puts the apology into its table.

There are two ways to notice it. The line about the kind of the text says `text/html`, which is a page, and we wanted `application/json`. The function `meaning` looks at that. And if the service lies about the kind too, then `Read` cannot make a record of it and tells you how the text begins, with `<!doctype html>`.

::: check chk:ask-a-small-server
1. The practice server listens at `127.0.0.1`. Can your neighbour's computer ask it?
2. Look at @fig:dbs-check-status. Which of the four answers makes the program wait? Which one ends with a correction in your list?
3. A record comes with `"unit": "kg/mol"` and `"mass": 0.018015`. Is it wrong? What does `Check` do?
4. Why is a status of 200 not enough to keep an answer?
:::
