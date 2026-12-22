// Command glass-of-sea finds the pH and all forms of the carbon in sea water from two measured numbers (docs/plan/volumes/P2.md, Chapter 13).
// README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P2/glass-of-sea/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "glass-of-sea:", err)
		os.Exit(1)
	}
}

const micro = 1e-6

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("glass-of-sea", flag.ContinueOnError)
	fs.SetOutput(w)
	alkalinity := fs.Float64("alkalinity", 2304.7, "the total alkalinity, umol/kg")
	carbon := fs.Float64("carbon", 2002.2, "the total carbon, umol/kg")
	ph := fs.Float64("ph", 8.04, "the pH, on the total scale")
	air := fs.Float64("air", 425, "the pressure of CO2 in the air that is at rest with the water, uatm")
	t := fs.Float64("t", 25.75, "the temperature, °C")
	salinity := fs.Float64("salinity", 35, "the salinity")
	borate := fs.Bool("borate", true, "count the borate; -borate=false forgets it")
	pure := fs.Bool("pure", false, "take the constants of pure water, which is wrong for the sea")
	d1 := fs.Float64("dpk1", 0, "a number to add to pK1, to see what an error of it does")
	d2 := fs.Float64("dpk2", 0, "a number to add to pK2")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}

	// The two numbers that the user gives. Without any, those of the sea near Hawaii.
	var m model.Known
	words := ""
	a, c, p := *alkalinity*micro, *carbon*micro, *air*micro
	take := func(name string) {
		switch name {
		case "alkalinity":
			m.Alkalinity = &a
			words += fmt.Sprintf(" -alkalinity %g", *alkalinity)
		case "carbon":
			m.Carbon = &c
			words += fmt.Sprintf(" -carbon %g", *carbon)
		case "ph":
			m.PH = ph
			words += fmt.Sprintf(" -ph %g", *ph)
		case "air":
			m.Pressure = &p
			words += fmt.Sprintf(" -air %g", *air)
		}
	}
	fs.Visit(func(f *flag.Flag) { take(f.Name) })
	if words == "" {
		take("alkalinity")
		take("carbon")
	}
	k, err := model.Sea(*t, *salinity)
	if *pure {
		k, err = model.Pure(*t)
	}
	if err != nil {
		return err
	}
	if !*borate {
		k.Boron = 0
	}
	k.K1 *= math.Pow(10, -*d1)
	k.K2 *= math.Pow(10, -*d2)
	x, err := k.Solve(m)
	if err != nil {
		return err
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P2/glass-of-sea%s -t %g -salinity %g -borate=%t -pure=%t -dpk1 %g -dpk2 %g -out DIR", words, *t, *salinity, *borate, *pure, *d1, *d2))
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "pH %.3f   alkalinity %.1f and carbon %.1f umol/kg   at rest with air of %.1f uatm CO2\n", x.PH, x.Alkalinity/micro, x.Carbon/micro, x.Pressure/micro)
	fmt.Fprintf(w, "CO2 %.2f   HCO3- %.1f   CO3-- %.1f   B(OH)4- %.1f   OH- %.2f   H+ %.4f umol/kg\n", x.CO2/micro, x.HCO3/micro, x.CO3/micro, x.Borate/micro, x.OH/micro, x.H/micro)
	if !*pure {
		fmt.Fprintf(w, "[Ca++][CO3--] is %.2f times what fills the water with aragonite\n", x.Omega)
	}

	// The same water below other air: the alkalinity stays, and gas goes in or out.
	var rows [][]float64
	add := func(x model.Water) {
		rows = append(rows, []float64{round(x.Pressure/micro, 3), round(x.PH, 4), round(x.Carbon/micro, 2), round(x.CO2/micro, 3), round(x.HCO3/micro, 2), round(x.CO3/micro, 2), round(x.Borate/micro, 2), round(x.Omega, 3)})
	}
	for p := 180; p <= 1200; p += 10 {
		q := float64(p) * micro
		y, err := k.Solve(model.Known{Alkalinity: &x.Alkalinity, Pressure: &q})
		if err != nil {
			return err
		}
		add(y)
	}
	if err := d.CSV("air.csv", []string{"co2_uatm", "ph", "carbon", "co2", "hco3", "co3", "borate", "omega_aragonite"}, rows, 9); err != nil {
		return err
	}

	// The shares of the three forms of the carbon at each pH.
	rows = nil
	for i := 40; i <= 110; i++ {
		h, one := float64(i)/10, 1.0
		y, err := k.Solve(model.Known{PH: &h, Carbon: &one})
		if err != nil {
			return err
		}
		rows = append(rows, []float64{h, round(100*y.CO2, 4), round(100*y.HCO3, 4), round(100*y.CO3, 4)})
	}
	if err := d.CSV("shares.csv", []string{"ph", "co2_percent", "hco3_percent", "co3_percent"}, rows, 9); err != nil {
		return err
	}
	pk := func(k float64) any {
		if k == 0 {
			return nil
		}
		return round(-math.Log10(k), 4)
	}
	return d.JSON("summary.json", map[string]any{"t_c": *t, "salinity": *salinity, "borate_counts": *borate, "pure_water": *pure, "dpk1": *d1, "dpk2": *d2,
		"ph": round(x.PH, 4), "alkalinity_umol_kg": round(x.Alkalinity/micro, 2), "carbon_umol_kg": round(x.Carbon/micro, 2), "co2_air_uatm": round(x.Pressure/micro, 2),
		"co2_umol_kg": round(x.CO2/micro, 3), "hco3_umol_kg": round(x.HCO3/micro, 2), "co3_umol_kg": round(x.CO3/micro, 2), "borate_umol_kg": round(x.Borate/micro, 2),
		"oh_umol_kg": round(x.OH/micro, 3), "h_umol_kg": round(x.H/micro, 6), "omega_aragonite": round(x.Omega, 3),
		"pk0": pk(k.K0), "pk1": pk(k.K1), "pk2": pk(k.K2), "pkb": pk(k.KB), "pkw": pk(k.KW), "boron_umol_kg": round(k.Boron/micro, 2)})
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
