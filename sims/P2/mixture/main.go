// Command mixture finds where reactions stop, from their constants K and the amounts at the start
// (docs/plan/volumes/P2.md, Chapter 5). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/sims/chem/eq"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "mixture:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("mixture", flag.ContinueOnError)
	fs.SetOutput(w)
	var equations []string
	var ks []float64
	fs.Func("r", "a reaction, as 'N2O4 = 2 NO2'; may come more than once", func(s string) error {
		equations = append(equations, s)
		return nil
	})
	fs.Func("k", "its constant K, for bar and mol/L; one for each -r", func(s string) error {
		x, err := strconv.ParseFloat(s, 64)
		ks = append(ks, x)
		return err
	})
	start := fs.String("start", "N2O4=1", "the amounts at the start, mol, as 'N2O4=1,NO2=0.5'")
	p := fs.Float64("p", 1, "the pressure in bar, which stays; 0 for a fixed volume")
	v := fs.Float64("v", 0, "the volume in L of the solution, and of the gases when p is 0")
	t := fs.Float64("t", 25, "the temperature in °C, for gases at a fixed volume")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if len(equations) == 0 && len(ks) == 0 {
		equations, ks = []string{"N2O4 = 2 NO2"}, []float64{0.148}
	}
	s, err := read(equations, ks, *start)
	if err != nil {
		return err
	}
	s.Mix.P, s.Mix.V, s.Mix.T = *p, *v, *t+273.15
	end, err := s.Mix.Solve(s.Rs...)
	if err != nil {
		return err
	}
	command := "go run ./P2/mixture"
	for i, e := range equations {
		command += fmt.Sprintf(" -r '%s' -k %g", e, ks[i])
	}
	d, err := out.New(*dir, fmt.Sprintf("%s -start '%s' -p %g -v %g -t %g -out DIR", command, *start, *p, *v, *t))
	if err != nil {
		return err
	}

	fmt.Fprintln(w, "substance        start (mol)     end (mol)   at the end")
	var list []map[string]any
	for i, name := range s.Names {
		one := map[string]any{"name": name, "start_mol": s.Mix.N[i], "end_mol": figures(end.N[i])}
		a := math.Exp(end.LnActivity()[i])
		text := ""
		switch s.Mix.Phase[i] {
		case eq.Gas:
			one["pressure_bar"] = figures(a)
			text = fmt.Sprintf("%.4g bar", a)
		case eq.Solute:
			one["concentration_mol_per_L"] = figures(a)
			text = fmt.Sprintf("%.4g mol/L", a)
		}
		list = append(list, one)
		fmt.Fprintf(w, "%-14s %13.6g %13.6g   %s\n", name, s.Mix.N[i], end.N[i], text)
	}
	summary := map[string]any{"p_bar": *p, "v_L": *v, "t_C": *t, "substances": list}
	var reactions []map[string]any
	for i, r := range s.Rs {
		one := map[string]any{"equation": equations[i], "K": ks[i]}
		if q := end.LnQ(r); math.Abs(q-r.LnK) > 1e-6 || math.IsNaN(q) {
			one["stopped"] = "a substance is gone before Qr = K"
			fmt.Fprintf(w, "%s: a substance is gone before Qr = K\n", equations[i])
		}
		reactions = append(reactions, one)
	}
	summary["reactions"] = reactions

	if len(s.Rs) == 1 {
		r := s.Rs[0]
		extent := 0.0
		for i, n := range r.Nu {
			if n != 0 {
				extent = (end.N[i] - s.Mix.N[i]) / n
			}
		}
		summary["extent_mol"] = figures(extent)
		if err := curves(d, s, extent); err != nil {
			return err
		}
	}
	return d.JSON("summary.json", summary)
}

// curves writes ln Qr - ln K and the energy against the extent of a single reaction, and the end against the pressure.
func curves(d *out.Dir, s *System, extent float64) error {
	r := s.Rs[0]
	lo, hi := s.Mix.Limits(r)
	g0 := s.Mix.Go(r, extent).Gibbs([]float64{extent}, s.Rs)
	const points = 200
	var rows [][]float64
	for i := range points + 1 {
		x := lo + (hi-lo)*float64(i)/points
		if i == points {
			x = hi
		}
		m := s.Mix.Go(r, x)
		q := m.LnQ(r) - r.LnK
		if math.IsInf(q, 0) || math.IsNaN(q) {
			continue // at a limit a substance is gone, and the logarithm has no value
		}
		rows = append(rows, []float64{round(x, 8), round(q, 5), round(m.Gibbs([]float64{x}, s.Rs)-g0, 6)})
	}
	if err := d.CSV("extent.csv", []string{"extent_mol", "ln_q_over_k", "energy_over_rt"}, rows, 9); err != nil {
		return err
	}
	if s.Mix.P == 0 {
		return nil
	}
	rows = nil
	for i := -40; i <= 40; i++ { // from a hundredth of the pressure to a hundred times
		m := s.Mix
		m.P = s.Mix.P * math.Pow(10, float64(i)/20)
		e, err := m.Solve(r)
		if err != nil {
			return err
		}
		row := []float64{figures(m.P)}
		for _, n := range e.N {
			row = append(row, round(n, 7))
		}
		rows = append(rows, row)
	}
	head := []string{"p_bar"}
	for _, n := range s.Names {
		head = append(head, n+"_mol")
	}
	return d.CSV("pressure.csv", head, rows, 8)
}

// figures keeps seven figures, so that the files are the same on every machine.
func figures(x float64) float64 {
	y, _ := strconv.ParseFloat(strconv.FormatFloat(x, 'g', 7, 64), 64)
	return y
}

// round keeps some decimals.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
