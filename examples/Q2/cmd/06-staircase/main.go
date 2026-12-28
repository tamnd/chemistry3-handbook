// The program 06-staircase reads one file for each gas and prints the way from E to G at 298.15 K and 1 bar.
package main

import (
	"fmt"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/states"
)

func main() {
	if len(os.Args) < 2 {
		fmt.Fprintln(os.Stderr, "give me one file or more, as Q2/data/06-nitrogen.txt")
		os.Exit(2)
	}
	for _, name := range os.Args[1:] {
		if err := show(name); err != nil {
			fmt.Fprintf(os.Stderr, "%s: %v\n", name, err)
			os.Exit(1)
		}
	}
}

func show(name string) error {
	file, err := os.Open(name)
	if err != nil {
		return err
	}
	defer file.Close()
	gas, err := states.Read(file)
	if err != nil {
		return err
	}
	const T, bar = 298.15, 1e5
	s := gas.Staircase(T, bar, states.Shake)
	m := gas.Staircase(T, bar, states.Mixed)
	fmt.Println(gas.Name)
	fmt.Printf("  E at the minimum  %14.1f kJ/mol\n", s.Energy)
	fmt.Printf("  zero point        %14.1f\n", s.Zero)
	fmt.Printf("  heat with pV      %14.1f\n", s.Heat)
	fmt.Printf("  H                 %14.1f\n", s.Enthalpy())
	fmt.Printf("  -T S              %14.1f\n", -s.Order)
	fmt.Printf("  G                 %14.1f\n", s.Gibbs())
	fmt.Printf("  S = %.2f flight + %.2f turn + %.2f shaking = %.2f J/(mol K)\n", s.Fly, s.Turn, s.Shake, s.Entropy())
	fmt.Printf("  with the mixing rule S = %.2f J/(mol K) and G = %.1f kJ/mol\n", m.Entropy(), m.Gibbs())
	if s.LeftOut > 0 {
		fmt.Printf("  %d imaginary wave left out: this is no minimum\n", s.LeftOut)
	}
	return nil
}
