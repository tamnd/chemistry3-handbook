package states

import (
	"bufio"
	"fmt"
	"io"
	"strconv"
	"strings"
)

// Gas is one molecule as a program leaves it: the energy at the minimum in hartree, the mass in u, the
// constants of turning and the waves in 1/cm. A wave with a minus sign is imaginary.
type Gas struct {
	Name      string
	Energy    float64
	Mass      float64
	Same      int
	Constants []float64
	Waves     []float64
}

// Steps are the steps of the staircase in kJ/mol, and the three parts of the entropy in J/(mol K).
type Steps struct {
	Energy, Zero, Heat, Order float64
	Fly, Turn, Shake          float64
	LeftOut                   int
}

// Enthalpy gives H(T) in kJ/mol, and Gibbs gives G(T).
func (s Steps) Enthalpy() float64 { return s.Energy + s.Zero + s.Heat }

// Gibbs gives the Gibbs energy in kJ/mol.
func (s Steps) Gibbs() float64 { return s.Enthalpy() - s.Order }

// Entropy gives the whole entropy in J/(mol K).
func (s Steps) Entropy() float64 { return s.Fly + s.Turn + s.Shake }

// region staircase

// Staircase climbs from the energy of one molecule to the Gibbs energy of a mole. shake is the rule for
// the entropy of a wave, Shake or Mixed.
func (g Gas) Staircase(T, pressure float64, shake func(wave, T float64) float64) Steps {
	s := Steps{Energy: hartree * g.Energy}
	s.Fly = Flight(g.Mass, T, pressure)
	s.Turn = Turn(g.Constants, g.Same, T)
	half := R * T / 2000                // kJ/mol for each square in the energy
	s.Heat = 5 * half                   // three for the flight and two for pV
	s.Heat += float64(g.turns()) * half // two or three for the turning
	for _, wave := range g.Waves {
		if wave <= 0 { // an imaginary wave is no spring
			s.LeftOut++
			continue
		}
		s.Zero += Zero(wave)
		s.Heat += Warm(wave, T)
		s.Shake += shake(wave, T)
	}
	s.Order = T * s.Entropy() / 1000
	return s
}

// endregion

// turns gives the number of axes about which the molecule turns.
func (g Gas) turns() int {
	if len(g.Constants) == 1 {
		return 2
	}
	return len(g.Constants)
}

// Read reads one gas: lines with a word and its numbers. A line that begins with # is a remark.
func Read(r io.Reader) (Gas, error) {
	g := Gas{Same: 1}
	lines := bufio.NewScanner(r)
	for n := 1; lines.Scan(); n++ {
		words := strings.Fields(lines.Text())
		if len(words) == 0 || strings.HasPrefix(words[0], "#") {
			continue
		}
		if words[0] == "name" {
			g.Name = strings.Join(words[1:], " ")
			continue
		}
		var numbers []float64
		for _, w := range words[1:] {
			x, err := strconv.ParseFloat(w, 64)
			if err != nil {
				return g, fmt.Errorf("line %d: %q is not a number", n, w)
			}
			numbers = append(numbers, x)
		}
		one := words[0] == "energy" || words[0] == "mass" || words[0] == "same"
		if one && len(numbers) != 1 {
			return g, fmt.Errorf("line %d: %s has %d numbers, and it needs one", n, words[0], len(numbers))
		}
		switch words[0] {
		case "energy":
			g.Energy = numbers[0]
		case "mass":
			g.Mass = numbers[0]
		case "same":
			g.Same = int(numbers[0])
		case "turn":
			g.Constants = numbers
		case "waves":
			g.Waves = append(g.Waves, numbers...)
		default:
			return g, fmt.Errorf("line %d: the word %q is not known", n, words[0])
		}
	}
	if g.Mass <= 0 {
		return g, fmt.Errorf("no mass was given")
	}
	if g.Same < 1 {
		return g, fmt.Errorf("the number of equal turns is %d, and it is at least 1", g.Same)
	}
	if n := len(g.Constants); n == 2 || n > 3 {
		return g, fmt.Errorf("there are %d constants of turning, and it is 0, 1 or 3", n)
	}
	return g, lines.Err()
}
