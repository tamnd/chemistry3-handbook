// Command collide runs a crowd of hard discs that react when they meet with enough energy, and gets the rate law and the
// line of Arrhenius from it (docs/plan/roadmap/P-physical.md, P2). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"sync"

	"github.com/tamnd/chemistry3-handbook/sims/P2/collide/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/discs"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "collide:", err)
		os.Exit(1)
	}
}

// The temperatures of the line of Arrhenius, in K.
var temps = []float64{250, 300, 350, 400, 500, 600}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("collide", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 1000, "discs of A, and as many of B")
	ea := fs.Float64("ea", model.Ea, "the energy along the line of centres that a reaction needs, kJ/mol")
	T := fs.Float64("t", 400, "temperature of the speeds and of the decay, K")
	radius := fs.Float64("radius", model.Radius, "radius of a disc, nm")
	mass := fs.Float64("mass", model.Mass, "mass of a disc, u")
	cover := fs.Float64("cover", 0.05, "part of the area of the box under the discs")
	events := fs.Int("events", 3000, "reactions for each point of arrhenius.csv and orders.csv")
	seed := fs.Uint64("seed", 1921, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if *events < 100 || *n < 20 {
		return fmt.Errorf("want 100 reactions or more, and 20 discs of A or more")
	}
	if !(*ea > 0 && *ea/(model.R*temps[0]) < 20) {
		return fmt.Errorf("want an energy above 0 that a hit can have: less than 20 RT at %g K", temps[0])
	}
	mix := model.Mix{A: *n, B: *n, Phi: *cover, T: *T, Barrier: *ea, Radius: *radius, Mass: *mass}
	if _, err := mix.Crowd(*seed, 0); err != nil {
		return err
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P2/collide -n %d -ea %g -t %g -radius %g -mass %g -cover %g -events %d -seed %d -out DIR",
		*n, *ea, *T, *radius, *mass, *cover, *events, *seed))
	if err != nil {
		return err
	}
	if err := speeds(d, mix, *seed); err != nil {
		return err
	}
	k, err := decay(d, w, mix, *seed)
	if err != nil {
		return err
	}
	if err := small(d, w, mix, *seed); err != nil {
		return err
	}
	a, b, err := orders(d, w, mix, float64(*events), *seed)
	if err != nil {
		return err
	}
	steady, used, err := arrhenius(d, w, mix, float64(*events), *seed)
	if err != nil {
		return err
	}
	return d.JSON("summary.json", map[string]any{
		"discs_of_A": *n, "discs_of_B": *n, "barrier_kJ_mol": *ea, "temperature_K": *T, "radius_nm": *radius, "mass_u": *mass,
		"cover": *cover, "events": *events, "seed": *seed, "side_nm": round(mix.Side(), 4),
		"k_nm2_ps": round(k, 7), "k_theory_nm2_ps": round(mix.Theory(), 7),
		"order_A": round(a.B, 3), "order_A_error": round(a.ErrB, 3), "order_B": round(b.B, 3), "order_B_error": round(b.ErrB, 3),
		"Ea_steady_kJ_mol": round(-steady.B, 3), "Ea_steady_error_kJ_mol": round(steady.ErrB, 3),
		"Ea_used_up_kJ_mol": round(-used.B, 3), "Ea_used_up_error_kJ_mol": round(used.ErrB, 3),
	})
}

// speeds writes how the collisions spread the speeds: the part of the discs in each step of the speed, for a crowd that
// starts with one speed, after 1 and 20 collisions for each disc, and the law of Maxwell and Boltzmann.
func speeds(d *out.Dir, m model.Mix, seed uint64) error {
	const bins, boxes = 40, 10
	top := 4 * math.Sqrt(model.R*m.T/m.Mass)
	part := make([][3]float64, bins)
	n := m.A + m.B
	for r := range boxes {
		b, err := discs.New(n, m.Side(), m.Radius, m.Mass, m.T, seed, uint64(1000+r))
		if err != nil {
			return err
		}
		for k, more := range []int{0, 1, 19} {
			b.Warm(more)
			for _, v := range b.Speeds() {
				part[min(bins-1, int(v/top*bins))][k] += 1 / float64(n*boxes)
			}
		}
	}
	tail := func(v float64) float64 { return math.Exp(-m.Mass * v * v / (2 * model.R * m.T)) }
	var rows [][]float64
	for k, p := range part {
		lo, hi := top*float64(k)/bins, top*float64(k+1)/bins
		rows = append(rows, []float64{round((lo+hi)/2, 6), round(p[0], 6), round(p[1], 6), round(p[2], 6), round(tail(lo)-tail(hi), 6)})
	}
	return d.CSV("speeds.csv", []string{"speed_nm_ps", "start", "hits_1", "hits_20", "maxwell"}, rows, 6)
}

// decay follows one crowd in which A and B are used up, and gives its rate constant.
func decay(d *out.Dir, w io.Writer, m model.Mix, seed uint64) (float64, error) {
	c, err := m.Crowd(seed, 1)
	if err != nil {
		return 0, err
	}
	end, area := 2*m.HalfLife(), m.Side()*m.Side()
	const steps = 200
	var left []int
	for i := range steps + 1 {
		c.Run(end * float64(i) / steps)
		left = append(left, c.Count[model.A])
	}
	k, e := c.K()
	var rows [][]float64
	for i, a := range left {
		t := end * float64(i) / steps
		rows = append(rows, []float64{round(t, 3), float64(a), round(model.Left(float64(m.A), float64(m.B), k/area, t), 4),
			round(model.Left(float64(m.A), float64(m.B), m.Theory()/area, t), 4)})
	}
	fmt.Fprintf(w, "%g K: %d hits, %d of them A with B, %d with enough energy\n", m.T, c.Hits, c.Meetings, c.Reactions)
	fmt.Fprintf(w, "the crowd shows k = %.5f +- %.5f nm^2/ps, and the theory of a gas at equilibrium gives %.5f\n", k, e, m.Theory())
	return k, d.CSV("decay.csv", []string{"t_ps", "A_crowd", "A_law", "A_theory"}, rows, 8)
}

// small writes the box of the moving figure collide-crowd at three times: 25 discs of A and 25 of B in a square of 8 nm.
func small(d *out.Dir, w io.Writer, m model.Mix, seed uint64) error {
	const n, side, run = 25, 8, 6
	c, err := model.NewCrowd(n, n, 0, side, m.Radius, m.Mass, m.T, m.Barrier, seed, run)
	if err != nil {
		return err
	}
	var rows [][]float64
	for _, t := range []float64{0, 40, 200} {
		c.Run(t)
		for i, kind := range c.Kind {
			x, y := c.Place(i)
			rows = append(rows, []float64{t, float64(i + 1), float64(kind), round(x, 4), round(y, 4)})
		}
		fmt.Fprintf(w, "the small box after %g ps: %d hits of A with B, %d reactions\n", t, c.Meetings, c.Reactions)
	}
	return d.CSV("small-box.csv", []string{"t_ps", "disc", "kind", "x_nm", "y_nm"}, rows, 6)
}

// job is a crowd to run, and its result. each runs them at the same time; a job has its own random numbers, so the order
// does not matter.
type job struct {
	mix    model.Mix
	steady bool
	run    uint64

	n       int // reactions
	k, err  float64
	rate    float64 // reactions in 1 ps
	failure error
}

func each(jobs []job, events float64, seed uint64) error {
	var wg sync.WaitGroup
	for i := range jobs {
		wg.Go(func() {
			j := &jobs[i]
			var c *model.Crowd
			if j.steady {
				c, j.failure = j.mix.Steady(events, seed, j.run)
			} else if c, j.failure = j.mix.Crowd(seed, j.run); j.failure == nil {
				c.Run(j.mix.HalfLife())
			}
			if j.failure == nil {
				j.n, j.rate = c.Reactions, float64(c.Reactions)/c.Now
				j.k, j.err = c.K()
				if j.n == 0 {
					j.failure = fmt.Errorf("no reaction at %g K", j.mix.T)
				}
			}
		})
	}
	wg.Wait()
	for _, j := range jobs {
		if j.failure != nil {
			return j.failure
		}
	}
	return nil
}

// orders measures the rate with other numbers of A and of B at one temperature, as in the method of initial rates.
func orders(d *out.Dir, w io.Writer, m model.Mix, events float64, seed uint64) (a, b stat.Line, err error) {
	m.T = temps[len(temps)-1]
	half := m.A / 2
	var jobs []job
	for i, n := range []int{half / 2, half, 2 * half} {
		of := m
		of.A, of.B, of.S = n, half, 3*half-n
		jobs = append(jobs, job{mix: of, steady: true, run: uint64(100 + i)})
	}
	for i, n := range []int{half / 2, half, 2 * half} {
		of := m
		of.A, of.B, of.S = half, n, 3*half-n
		jobs = append(jobs, job{mix: of, steady: true, run: uint64(110 + i)})
	}
	if err = each(jobs, events, seed); err != nil {
		return
	}
	var rows [][]float64
	var x, y, bar []float64
	for i, j := range jobs {
		rows = append(rows, []float64{float64(j.mix.A), float64(j.mix.B), float64(j.mix.S), float64(j.n), round(j.rate, 6), round(j.rate/math.Sqrt(float64(j.n)), 6)})
		n := j.mix.A
		if i >= 3 {
			n = j.mix.B
		}
		x, y, bar = append(x, math.Log(float64(n))), append(y, math.Log(j.rate)), append(bar, 1/math.Sqrt(float64(j.n)))
	}
	if a, err = stat.Fit(x[:3], y[:3], bar[:3]); err != nil {
		return
	}
	if b, err = stat.Fit(x[3:], y[3:], bar[3:]); err != nil {
		return
	}
	fmt.Fprintf(w, "%g K: the order in A is %.3f +- %.3f, and in B %.3f +- %.3f\n", m.T, a.B, a.ErrB, b.B, b.ErrB)
	return a, b, d.CSV("orders.csv", []string{"A", "B", "S", "reactions", "rate_per_ps", "rate_error_per_ps"}, rows, 6)
}

// arrhenius measures k at each temperature in two ways: with the numbers of A and B kept as they are, and with A and B
// used up to one half. The lines are ln(k/sqrt(T)) against 1/RT, so that the slope is -Ea of collision theory.
func arrhenius(d *out.Dir, w io.Writer, m model.Mix, events float64, seed uint64) (steady, used stat.Line, err error) {
	const boxes = 3
	var jobs []job
	for i, T := range temps {
		of := m
		of.T = T
		jobs = append(jobs, job{mix: of, steady: true, run: uint64(200 + 10*i)})
		for r := range boxes {
			jobs = append(jobs, job{mix: of, run: uint64(200 + 10*i + 1 + r)})
		}
	}
	if err = each(jobs, events, seed); err != nil {
		return
	}
	var rows [][]float64
	var x, ys, es, yu, eu []float64
	for i, T := range temps {
		s := jobs[(boxes+1)*i]
		n, sum := 0, 0.0 // the boxes in one: all the reactions over all the pairs x time
		for _, j := range jobs[(boxes+1)*i+1 : (boxes+1)*(i+1)] {
			n += j.n
			sum += float64(j.n) / j.k
		}
		k := float64(n) / sum
		e := k / math.Sqrt(float64(n))
		x = append(x, 1/(model.R*T))
		ys, es = append(ys, math.Log(s.k/math.Sqrt(T))), append(es, s.err/s.k)
		yu, eu = append(yu, math.Log(k/math.Sqrt(T))), append(eu, e/k)
		rows = append(rows, []float64{T, round(1000/T, 6), round(s.k, 8), round(s.err, 8), round(k, 8), round(e, 8), round(s.mix.Theory(), 8)})
	}
	if steady, err = stat.Fit(x, ys, es); err != nil {
		return
	}
	if used, err = stat.Fit(x, yu, eu); err != nil {
		return
	}
	fmt.Fprintf(w, "the slope of ln(k/sqrt(T)) gives Ea = %.2f +- %.2f kJ/mol, and %.2f +- %.2f when A and B are used up; the set value is %g\n",
		-steady.B, steady.ErrB, -used.B, used.ErrB, m.Barrier)
	return steady, used, d.CSV("arrhenius.csv", []string{"T_K", "per_T_1000_K", "k_nm2_ps", "k_error_nm2_ps", "k_used_up_nm2_ps", "k_used_up_error_nm2_ps", "k_theory_nm2_ps"}, rows, 6)
}

// round keeps some decimals, so that a value near zero is the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
