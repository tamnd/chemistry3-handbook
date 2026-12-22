// Command alpha-scatter shoots alpha particles at a gold foil whose atoms have their positive charge in a point or in a
// ball as large as the atom (docs/plan/volumes/P1.md, Chapter 4). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "alpha-scatter:", err)
		os.Exit(1)
	}
}

const step = 0.05 // a step of a path, as a part of the distance from the centre

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("alpha-scatter", flag.ContinueOnError)
	fs.SetOutput(w)
	z := fs.Float64("z", 79, "elementary charges in the centre of an atom")
	e := fs.Float64("energy", 7.687, "energy of an alpha particle in MeV")
	molar := fs.Float64("molar", 196.97, "mass of one mole of the metal in g")
	density := fs.Float64("density", 19.288, "density of the metal in g/cm3")
	thick := fs.Float64("thickness", 0.4, "thickness of the foil in micrometres")
	ball := fs.Float64("ball", 1, "radius of the ball of charge of the second model, as a part of the radius of the atom")
	paths := fs.Int("paths", 100000, "particles for each model")
	seed := fs.Uint64("seed", 1911, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *dir == "":
		return fmt.Errorf("give the output folder with -out")
	case !(*z > 0 && *e > 0 && *molar > 0 && *density > 0 && *thick > 0 && *ball > 0 && *ball <= 1) || *paths < 1000:
		return fmt.Errorf("want numbers above 0, a ball that is not larger than the atom, and 1000 particles or more")
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P1/alpha-scatter -z %g -energy %g -molar %g -density %g -thickness %g -ball %g -paths %d -seed %d -out DIR",
		*z, *e, *molar, *density, *thick, *ball, *paths, *seed))
	if err != nil {
		return err
	}

	// The atoms in a cube: n in 1/fm^3, the radius A is half of the side of the cube that one atom has.
	n := *density / *molar * 6.02214076e23 * 1e-39
	radius := math.Cbrt(1/n) / 2
	m := n * *thick * 1e9 // atoms in each fm^2 of the foil
	point, fat := atom{*z, 0, radius}, atom{*z, *ball * radius, radius}
	b := nearest(*z, *e)

	// The point: only a path that comes close turns far. All paths with p below reach turn by more than 10 degrees, and
	// the chance of a particle to come so close to one of the atoms is m pi reach^2.
	const first, width, bins = 10, 5, 34
	reach := miss(*z, *e, first)
	turns := near(point, *e, reach, *paths, stat.Rand(*seed, 1))
	chance := m * math.Pi * reach * reach / float64(*paths)
	count, over90 := make([]float64, bins), 0.0
	for _, t := range turns {
		if i := int((t - first) / width); t >= first && i < bins {
			count[i]++
		}
		if t > 90 {
			over90 += chance
		}
	}
	var rows [][]float64
	for i, c := range count {
		lo, hi := float64(first+i*width), float64(first+(i+1)*width)
		solid := 2 * math.Pi * (math.Cos(lo*math.Pi/180) - math.Cos(hi*math.Pi/180))
		rows = append(rows, []float64{(lo + hi) / 2, c, c * chance / solid, mean(*z, *e, m, lo, hi)})
	}
	if err := d.CSV("point.csv", []string{"angle_deg", "paths", "part_per_sr", "formula_per_sr"}, rows, 5); err != nil {
		return err
	}

	// The fat ball: every atom on the way turns the particle a little, in a direction at random.
	thin := foil(fat, *e, m, *paths, stat.Rand(*seed, 2))
	var s stat.Sample
	top := 0.0
	const fine = 0.05
	hist := make([]float64, 40)
	for _, t := range thin {
		s.Add(t)
		top = max(top, t)
		if i := int(t / fine); i < len(hist) {
			hist[i]++
		}
	}
	rows = nil
	for i, c := range hist {
		lo, hi := float64(i)*fine, float64(i+1)*fine
		solid := 2 * math.Pi * (math.Cos(lo*math.Pi/180) - math.Cos(hi*math.Pi/180))
		rows = append(rows, []float64{(lo + hi) / 2, c, c / float64(*paths) / solid})
	}
	if err := d.CSV("fat.csv", []string{"angle_deg", "particles", "part_per_sr"}, rows, 5); err != nil {
		return err
	}

	// The largest turn that one ball can give, against its radius.
	rows = nil
	for i := range 45 {
		r := 10 * math.Pow(10, float64(i)/10)
		if r > radius {
			break
		}
		rows = append(rows, []float64{r, atom{*z, r, radius}.largest(*e, step)})
	}
	rows = append(rows, []float64{radius, atom{*z, radius, radius}.largest(*e, step)})
	if err := d.CSV("largest.csv", []string{"ball_radius_fm", "largest_turn_deg"}, rows, 5); err != nil {
		return err
	}

	// Paths for a picture, within 320 fm of a point.
	rows = nil
	for i, p := range []float64{-150, -110, -75, -45, -24, -9, 3, 16, 34, 60, 92, 130} {
		last := state{math.Inf(1), 0, 0, 0}
		point.path(math.Abs(p), *e, step, func(q state) {
			if math.Hypot(q.x, q.y) < 320 && math.Hypot(q.x-last.x, q.y-last.y) > 6 {
				rows = append(rows, []float64{float64(i), p, q.x, math.Copysign(1, p) * q.y})
				last = q
			}
		})
	}
	if err := d.CSV("paths.csv", []string{"path", "p_fm", "x_fm", "y_fm"}, rows, 5); err != nil {
		return err
	}

	const digits = 4
	sum := map[string]any{
		"atom_radius_pm": round(radius/1000, digits), "atoms_per_fm2": round(m, digits),
		"nearest_fm": round(b, digits), "one_in_turns_more_than_90": round(1/over90, 3),
		"formula_one_in":  round(1/(m*math.Pi*b*b/4), digits),
		"ball_atoms_hit":  round(m*math.Pi*radius*radius, digits),
		"ball_one_atom":   round(fat.largest(*e, step), digits),
		"ball_foil_mean":  round(s.Mean(), 3),
		"ball_foil_most":  round(top, 3),
		"ball_hill_keV":   round(1000*(fat.hill(0)+2**z*coulomb/radius), digits),
		"ball_largest_fm": round(1.5*b, digits),
	}
	if err := d.JSON("summary.json", sum); err != nil {
		return err
	}
	fmt.Fprintf(w, "point: 1 in %.0f turns by more than 90 degrees; ball: the largest turn of %d particles is %.2f degrees\n", 1/over90, *paths, top)
	return nil
}

// near steps n paths whose distances p fill the disc with the radius reach evenly, and gives their turns in degrees.
func near(a atom, e, reach float64, n int, r *rand.Rand) []float64 {
	turns := make([]float64, n)
	for i := range turns {
		turns[i] = a.turn(reach*math.Sqrt((float64(i)+r.Float64())/float64(n)), e, step)
	}
	return turns
}

// foil sends n particles through a foil with m atoms in the unit of area. The turns of one atom are small, so they add as
// arrows in a plane. The number of atoms on the way follows the law of Poisson. A table of the turns saves the steps.
func foil(a atom, e, m float64, n int, r *rand.Rand) []float64 {
	const cells = 2000
	table := make([]float64, cells+1) // against p^2, because each part of the disc is as likely as any other
	for i := range table {
		table[i] = a.turn(a.A*math.Sqrt(float64(i)/cells)*(1-1e-9), e, step)
	}
	hits := m * math.Pi * a.A * a.A
	turns := make([]float64, n)
	for i := range turns {
		var x, y float64
		for t := r.ExpFloat64(); t < hits; t += r.ExpFloat64() {
			u := r.Float64() * cells
			j := int(u)
			turn := table[j] + (u-float64(j))*(table[j+1]-table[j])
			sin, cos := math.Sincos(2 * math.Pi * r.Float64())
			x += float64(turn * cos)
			y += float64(turn * sin)
		}
		turns[i] = math.Hypot(x, y)
	}
	return turns
}

// mean is the formula of Rutherford over a ring from lo to hi degrees, for each unit of solid angle.
func mean(z, e, m, lo, hi float64) float64 {
	p, q := miss(z, e, lo), miss(z, e, hi)
	return m * (p*p - q*q) / 2 / (math.Cos(lo*math.Pi/180) - math.Cos(hi*math.Pi/180))
}

func round(x float64, digits int) float64 {
	p := math.Pow(10, float64(digits-1)-math.Floor(math.Log10(math.Abs(x))))
	return math.Round(x*p) / p
}
