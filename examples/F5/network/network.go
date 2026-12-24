// Package network turns a list of the steps of a reaction into rate equations and follows them in time.
//
// A line of the list looks like "2 B -> B + C ; 3e7": what the step takes, what it gives, and its rate constant.
// The rate of a step is its constant times the concentration of each particle on the left side.
// The program does not choose a unit. All constants of a list must belong to one unit of concentration and to seconds.
package network

import (
	"fmt"
	"strconv"
	"strings"
)

// region type
// A Network is a list of steps. Step j has place j in the last four tables.
type Network struct {
	Names  []string    // the substances
	Left   [][]int     // Left[j]: the particles that step j takes, as places in Names
	Change [][]float64 // Change[j][i]: how many of substance i one step j makes
	K      []float64   // the rate constants
	Sun    [][]float64 // Sun[j]: three numbers when step j needs light, or none
}

// endregion

// most is the largest number that may stand before a name, and the largest number of particles on the left side.
const most = 3

// Read reads one step from each line. It skips empty lines and lines that begin with #.
func Read(lines []string) (Network, error) {
	var n Network
	for l, line := range lines {
		line = strings.TrimSpace(line)
		if line == "" || line[0] == '#' {
			continue
		}
		if err := n.add(line); err != nil {
			return Network{}, fmt.Errorf("line %d: %w", l+1, err)
		}
	}
	if len(n.K) == 0 {
		return Network{}, fmt.Errorf("the list has no step; wanted lines such as %q", "A -> B ; 0.04")
	}
	for j := range n.Change { // names that came later have a zero in the first rows
		for len(n.Change[j]) < len(n.Names) {
			n.Change[j] = append(n.Change[j], 0)
		}
	}
	return n, nil
}

// add reads one line and puts its step at the end of the list.
func (n *Network) add(line string) error {
	step, constant, ok := strings.Cut(line, ";")
	if !ok {
		return fmt.Errorf("found no ; in %q; wanted the constant after it", line)
	}
	left, right, ok := strings.Cut(step, "->")
	if !ok {
		return fmt.Errorf("found no arrow -> in %q", strings.TrimSpace(step))
	}
	takes, err := n.side(left)
	if err != nil {
		return err
	}
	if len(takes) > most {
		return fmt.Errorf("%d particles on the left side; a step has at most %d", len(takes), most)
	}
	gives, err := n.side(right)
	if err != nil {
		return err
	}
	k, sun, err := speed(constant)
	if err != nil {
		return err
	}
	// region change
	change := make([]float64, len(n.Names))
	for _, i := range takes {
		change[i]--
	}
	for _, i := range gives {
		change[i]++
	}
	// endregion
	n.Left = append(n.Left, takes)
	n.Change = append(n.Change, change)
	n.K = append(n.K, k)
	n.Sun = append(n.Sun, sun)
	return nil
}

// side reads one side, such as "B + C" or "2 B", and gives one place in Names for each particle.
func (n *Network) side(text string) ([]int, error) {
	var places []int
	for _, part := range strings.Split(text, " + ") {
		words := strings.Fields(part)
		count := 1
		if len(words) == 2 {
			c, err := strconv.Atoi(words[0])
			if err != nil || c < 1 || c > most {
				return nil, fmt.Errorf("found %q before %s; wanted a number from 1 to %d", words[0], words[1], most)
			}
			count, words = c, words[1:]
		}
		if len(words) != 1 {
			return nil, fmt.Errorf("found %q; wanted a name, or a number and a name", strings.TrimSpace(part))
		}
		if strings.ContainsAny(words[0], "+>;") || words[0][0] >= '0' && words[0][0] <= '9' {
			return nil, fmt.Errorf("found %q; is a space missing?", words[0])
		}
		i := n.place(words[0])
		for range count {
			places = append(places, i)
		}
	}
	return places, nil
}

// place gives the place of a name. A new name goes to the end.
func (n *Network) place(name string) int {
	for i, old := range n.Names {
		if old == name {
			return i
		}
	}
	n.Names = append(n.Names, name)
	return len(n.Names) - 1
}

// speed reads what stands after the semicolon: one constant, or the word sun and three numbers.
func speed(text string) (float64, []float64, error) {
	words := strings.Fields(text)
	light := len(words) == 4 && words[0] == "sun"
	if light {
		words = words[1:]
	} else if len(words) != 1 {
		return 0, nil, fmt.Errorf("found %q after the semicolon; wanted one constant, or sun and three numbers", strings.TrimSpace(text))
	}
	var values []float64
	for _, w := range words {
		v, err := strconv.ParseFloat(w, 64)
		if err != nil || !(v >= 0 && v < 1e300) {
			return 0, nil, fmt.Errorf("found the constant %q; wanted a number that is not negative", w)
		}
		values = append(values, v)
	}
	if light {
		return 0, values, nil // no light, no rate: see Light
	}
	return values[0], nil, nil
}

// Start gives the list of concentrations for the names in amounts. All others are zero.
func (n Network) Start(amounts map[string]float64) ([]float64, error) {
	c := make([]float64, len(n.Names))
	found := 0
	for i, name := range n.Names {
		if v, ok := amounts[name]; ok {
			c[i] = v
			found++
		}
	}
	if found < len(amounts) {
		for name := range amounts {
			if !n.has(name) {
				return nil, fmt.Errorf("%s stands in no step of the list", name)
			}
		}
	}
	return c, nil
}

func (n Network) has(name string) bool {
	for _, old := range n.Names {
		if old == name {
			return true
		}
	}
	return false
}
