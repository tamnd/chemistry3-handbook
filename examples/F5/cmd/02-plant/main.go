// Twenty-four small changes of the parser, one at a time, and which of four sets of tests see each of them.
// The files stay as they are: each change goes into a second file, and the compiler reads that one in place of the first.
//
//	go run ./F5/cmd/02-plant
package main

import (
	"encoding/json"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"time"

	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/right"
)

const file = "F5/hunt/right/parser.go"

// Each change stands in one line of the parser: what is there, and what is put in its place.
var changes = [][2]string{
	{`'a' <= r`, `'a' < r`},
	{`r <= 'z'`, `r < 'z'`},
	{`'0' <= r`, `'0' < r`},
	{`r <= '9'`, `r < '9'`},
	{`r == '·' || r == '*'`, `r == '·'`},
	{`next := i + 1`, `next := i + 2`},
	{`if next < len(signs) &&`, `if next < len(signs)-1 &&`},
	{`return 1, i`, `return 0, i`},
	{`return 1, i`, `return 1, i + 1`},
	{`n := 0`, `n := 1`},
	{`n = 10*n +`, `n = 9*n +`},
	{`n = 10*n +`, `n = n +`},
	{`into[name] + n*count`, `n*count`},
	{`into[name] + n*count`, `into[name] + n + count`},
	{`signs[i] == ')' && len(pile) > 1`, `signs[i] == ')' && len(pile) > 0`},
	{`add(pile[len(pile)-1], top, n)`, `add(pile[len(pile)-1], top, n*n)`},
	{`"position %d: found %q, which is no element", i+1`, `"position %d: found %q, which is no element", i`},
	{`top[name] = top[name] + n`, `top[name] = n`},
	{`top[name] = top[name] + n`, `top[name] = top[name] - n`},
	{`	if len(pile) > 1 {`, `	if len(pile) > 2 {`},
	{`if len(signs) == 0`, `if len(signs) == 1`},
	{`add(total, atoms, n)`, `add(total, atoms, n*n)`},
	{`i = next + 1`, `i = next + 2`},
	{`return string(signs[i:next]), next`, `return string(signs[i : i+1]), next`},
}

// Set is a list of formulas with their atoms, and a list of bad texts with their messages.
type Set struct {
	name  string
	good  []string // formula and atoms, one after the other
	bad   []string // each must give an error
	exact []string // text and message, one after the other
}

var six = Set{"six chosen", []string{
	"C12H22O11", "map[C:12 H:22 O:11]",
	"Ca(OH)2", "map[Ca:1 H:2 O:2]",
	"CH3COOH", "map[C:2 H:4 O:2]",
	"CuSO4·5H2O", "map[Cu:1 H:10 O:9 S:1]",
}, []string{"Water", "Ca(OH2"}, nil}

var sets = []Set{
	{"water only", []string{"H2O", "map[H:2 O:1]"}, nil, nil},
	{"ten of a kind", []string{
		"H2O", "map[H:2 O:1]", "CO2", "map[C:1 O:2]", "NH3", "map[H:3 N:1]", "CH4", "map[C:1 H:4]", "N2", "map[N:2]",
		"O2", "map[O:2]", "SO2", "map[O:2 S:1]", "SO3", "map[O:3 S:1]", "N2O", "map[N:2 O:1]", "H2O2", "map[H:2 O:2]",
	}, nil, nil},
	six,
	{"six and six edges", append([]string{
		"NaCl", "map[Cl:1 Na:1]",
		"C8H9NO2", "map[C:8 H:9 N:1 O:2]",
		"Na2SO4*10H2O", "map[H:20 Na:2 O:14 S:1]",
	}, six.good...), append([]string{"CaOH)2", ""}, six.bad...), []string{
		"Water", `position 1: found "Wa", which is no element`,
	}},
}

func main() {
	if len(os.Args) > 1 {
		for _, set := range sets {
			fmt.Print(red(set))
		}
		return
	}
	folder, err := os.MkdirTemp("", "plant")
	if err != nil {
		fmt.Println(err)
		return
	}
	defer os.RemoveAll(folder)
	body, err := os.ReadFile(file)
	if err != nil {
		fmt.Println(err)
		return
	}
	caught := make([]int, len(sets))
	for i, change := range append([][2]string{{"", ""}}, changes...) {
		if i > 0 && strings.Count(string(body), change[0]) != 1 {
			fmt.Printf("change %d: %q does not stand exactly once in the parser\n", i, change[0])
			return
		}
		answer, err := run(folder, strings.Replace(string(body), change[0], change[1], 1))
		fmt.Printf("%2d %-6s %s -> %s\n", i, answer, change[0], change[1])
		if err != nil || len(answer) != len(sets) {
			fmt.Println(err)
			return
		}
		for k := range sets {
			if answer[k] != '.' {
				caught[k]++
			}
		}
	}
	for k, set := range sets {
		n := len(set.good)/2 + len(set.bad)
		fmt.Printf("%-18s %2d tests, %2d of %d changes caught\n", set.name, n, caught[k], len(changes))
	}
}

// run compiles this program with another parser and gives its answer: a point for green and R for red, one for each set.
func run(folder, body string) (string, error) {
	other, list := filepath.Join(folder, "parser.go"), filepath.Join(folder, "list.json")
	path, err := filepath.Abs(file)
	if err != nil {
		return "", err
	}
	text, err := json.Marshal(map[string]map[string]string{"Replace": {path: other}})
	if err != nil {
		return "", err
	}
	if err := os.WriteFile(other, []byte(body), 0o644); err != nil {
		return "", err
	}
	if err := os.WriteFile(list, text, 0o644); err != nil {
		return "", err
	}
	out, err := exec.Command("go", "run", "-overlay", list, "./F5/cmd/02-plant", "sets").CombinedOutput()
	return string(out), err
}

// red runs one set. A parser that breaks down or never comes back has a red lamp, too.
func red(set Set) string {
	done := make(chan string, 1)
	go func() {
		defer func() {
			if recover() != nil {
				done <- "R"
			}
		}()
		for i := 0; i < len(set.good); i += 2 {
			atoms, err := right.Parse(set.good[i])
			if err != nil || fmt.Sprint(atoms) != set.good[i+1] {
				done <- "R"
				return
			}
		}
		for _, text := range set.bad {
			if _, err := right.Parse(text); err == nil {
				done <- "R"
				return
			}
		}
		for i := 0; i < len(set.exact); i += 2 {
			if _, err := right.Parse(set.exact[i]); err == nil || err.Error() != set.exact[i+1] {
				done <- "R"
				return
			}
		}
		done <- "."
	}()
	select {
	case answer := <-done:
		return answer
	case <-time.After(3 * time.Second):
		return "R"
	}
}
