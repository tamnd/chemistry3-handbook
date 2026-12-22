// Package model balances chemical equations with whole numbers only: it reads formulas with charges, writes the count of
// each element and of the charge as a matrix A, and finds every solution of A nu = 0 by exact row reduction.
package model

import (
	"fmt"
	"math/big"
	"strconv"
	"strings"
)

// Species is a formula with its atoms and its charge.
type Species struct {
	Name   string
	Atoms  map[string]int
	Order  []string // the elements in the order of the formula
	Charge int
}

// Parse reads a formula such as C2H5OH, Ca(OH)2, K4[Fe(CN)6], Ag+, Cu^2+, C6H5O7^3- or e-.
func Parse(s string) (Species, error) {
	sp := Species{Name: s, Atoms: map[string]int{}}
	bad := func(why string) (Species, error) { return Species{}, fmt.Errorf("formula %q: %s", s, why) }
	body, tail, caret := strings.Cut(s, "^")
	if !caret {
		if n := len(body); n > 0 && (body[n-1] == '+' || body[n-1] == '-') {
			body, tail = body[:n-1], body[n-1:]
		}
	}
	if caret && tail == "" {
		return bad("no charge after ^")
	}
	if tail != "" {
		sign := map[byte]int{'+': 1, '-': -1}[tail[len(tail)-1]]
		size := 1
		if num := tail[:len(tail)-1]; num != "" {
			v, err := strconv.Atoi(num)
			if err != nil || v < 1 {
				return bad("the charge is not a number and a sign")
			}
			size = v
		}
		if sign == 0 {
			return bad("the charge has no sign")
		}
		sp.Charge = sign * size
	}
	if body == "e" && sp.Charge == -1 { // the electron has a charge and no atoms
		return sp, nil
	}
	if body == "" {
		return bad("no atoms")
	}
	i := 0
	number := func() (int, bool) {
		j := i
		for j < len(body) && body[j] >= '0' && body[j] <= '9' {
			j++
		}
		if j == i {
			return 1, true
		}
		v, err := strconv.Atoi(body[i:j])
		i = j
		return v, err == nil && v > 0
	}
	stack := []map[string]int{{}} // one count for each open bracket
	var closes []byte             // the bracket that must close each of them
	add := func(el string, n int) {
		if _, seen := sp.Atoms[el]; !seen {
			sp.Atoms[el] = 0
			sp.Order = append(sp.Order, el)
		}
		stack[len(stack)-1][el] += n
	}
	for i < len(body) {
		switch ch := body[i]; {
		case ch == '(' || ch == '[':
			closes = append(closes, map[byte]byte{'(': ')', '[': ']'}[ch])
			stack = append(stack, map[string]int{})
			i++
		case ch == ')' || ch == ']':
			if len(closes) == 0 || closes[len(closes)-1] != ch || len(stack[len(stack)-1]) == 0 {
				return bad("a bracket does not fit")
			}
			closes = closes[:len(closes)-1]
			i++
			n, ok := number()
			if !ok {
				return bad("a wrong number")
			}
			inner := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for el, k := range inner {
				stack[len(stack)-1][el] += n * k
			}
		case ch >= 'A' && ch <= 'Z':
			j := i + 1
			for j < len(body) && body[j] >= 'a' && body[j] <= 'z' {
				j++
			}
			el := body[i:j]
			i = j
			n, ok := number()
			if !ok {
				return bad("a wrong number")
			}
			add(el, n)
		default:
			return bad(fmt.Sprintf("the character %q has no meaning here", ch))
		}
	}
	if len(stack) != 1 {
		return bad("a bracket does not close")
	}
	for el, n := range stack[0] {
		sp.Atoms[el] = n
	}
	return sp, nil
}

// Matrix gives the rows of A, one for each element in the order of its first use, and one for the charge when a species
// has a charge. The columns are the species.
func Matrix(list []Species) (rows []string, a [][]int64) {
	seen := map[string]bool{}
	charged := false
	for _, s := range list {
		charged = charged || s.Charge != 0
		for _, el := range s.Order {
			if !seen[el] {
				seen[el] = true
				rows = append(rows, el)
			}
		}
	}
	for _, el := range rows {
		r := make([]int64, len(list))
		for j, s := range list {
			r[j] = int64(s.Atoms[el])
		}
		a = append(a, r)
	}
	if charged {
		r := make([]int64, len(list))
		for j, s := range list {
			r[j] = int64(s.Charge)
		}
		rows, a = append(rows, "charge"), append(a, r)
	}
	return rows, a
}

// Step is one stage of the reduction: what was done to the rows, and the matrix after it.
type Step struct {
	Ops []string `json:"ops"`
	M   [][]int  `json:"matrix"`
}

// Reduce brings A to the form in which each pivot stands alone in its column. All numbers stay whole: a row may be
// multiplied by a whole number, another row may be added, and a common factor may be taken out. Each of these can be
// undone, so the solutions do not change. It gives back the reduced rows, the column of each pivot and the steps.
func Reduce(a [][]int64) (m [][]*big.Int, pivots []int, steps []Step) {
	for _, r := range a {
		row := make([]*big.Int, len(r))
		for j, x := range r {
			row[j] = big.NewInt(x)
		}
		m = append(m, row)
	}
	if len(m) == 0 {
		return
	}
	note := func(ops ...string) {
		if len(ops) > 0 || len(steps) == 0 {
			steps = append(steps, Step{ops, small(m)})
		}
	}
	note()
	r := 0
	for j := 0; j < len(m[0]) && r < len(m); j++ {
		p := r
		for p < len(m) && m[p][j].Sign() == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		if p != r {
			m[p], m[r] = m[r], m[p]
			note(fmt.Sprintf(`R_%d \leftrightarrow R_%d`, r+1, p+1))
		}
		var ops []string
		if m[r][j].Sign() < 0 {
			for k := range m[r] {
				m[r][k].Neg(m[r][k])
			}
			ops = append(ops, fmt.Sprintf(`R_%d \leftarrow -R_%d`, r+1, r+1))
		}
		for i := range m {
			if i == r || m[i][j].Sign() == 0 {
				continue
			}
			g := new(big.Int).GCD(nil, nil, new(big.Int).Abs(m[i][j]), m[r][j])
			keep := new(big.Int).Quo(m[r][j], g)
			take := new(big.Int).Quo(m[i][j], g)
			for k := range m[i] {
				x := new(big.Int).Mul(keep, m[i][k])
				m[i][k] = x.Sub(x, new(big.Int).Mul(take, m[r][k]))
			}
			f := content(m[i])
			for k := range m[i] {
				m[i][k].Quo(m[i][k], f)
			}
			ops = append(ops, op(i+1, r+1, keep, take, f))
		}
		note(ops...)
		pivots = append(pivots, j)
		r++
	}
	return m[:r], pivots, steps
}

// op writes R_i <- (keep R_i - take R_r)/f.
func op(i, r int, keep, take, f *big.Int) string {
	one := big.NewInt(1)
	term := func(x *big.Int, row int) string {
		if x.Cmp(one) == 0 {
			return fmt.Sprintf("R_%d", row)
		}
		return fmt.Sprintf("%sR_%d", x, row)
	}
	sign := "-"
	if take.Sign() < 0 {
		sign = "+"
	}
	s := fmt.Sprintf("%s %s %s", term(keep, i), sign, term(new(big.Int).Abs(take), r))
	if f.Cmp(one) != 0 {
		s = fmt.Sprintf("(%s)/%s", s, f)
	}
	return fmt.Sprintf(`R_%d \leftarrow %s`, i, s)
}

// content is the largest whole number that divides all entries, and 1 for a row of zeros.
func content(r []*big.Int) *big.Int {
	g := new(big.Int)
	for _, x := range r {
		g.GCD(nil, nil, g, new(big.Int).Abs(x))
	}
	if g.Sign() == 0 {
		return big.NewInt(1)
	}
	return g
}

func small(m [][]*big.Int) [][]int {
	out := make([][]int, len(m))
	for i, r := range m {
		for _, x := range r {
			out[i] = append(out[i], int(x.Int64()))
		}
	}
	return out
}

// Kernel gives one solution of A nu = 0 for each free column: whole numbers with no common factor, the free number
// positive and the other free numbers zero. Every solution is a sum of multiples of these. There are as many of them as
// there are independent reactions among the substances.
func Kernel(a [][]int64) [][]*big.Int {
	m, pivots, _ := Reduce(a)
	if len(a) == 0 {
		return nil
	}
	isPivot := map[int]bool{}
	for _, j := range pivots {
		isPivot[j] = true
	}
	var basis [][]*big.Int
	for free := range a[0] {
		if isPivot[free] {
			continue
		}
		// m[i][p] nu_p + m[i][free] nu_free = 0, so nu_free must be a multiple of m[i][p]/gcd for each row.
		size := big.NewInt(1)
		for i, p := range pivots {
			g := new(big.Int).GCD(nil, nil, new(big.Int).Abs(m[i][free]), m[i][p])
			d := new(big.Int).Quo(m[i][p], g)
			g.GCD(nil, nil, size, d)
			size.Mul(size, d.Quo(d, g))
		}
		v := make([]*big.Int, len(a[0]))
		for k := range v {
			v[k] = new(big.Int)
		}
		v[free].Set(size)
		for i, p := range pivots {
			x := new(big.Int).Mul(m[i][free], size)
			v[p].Neg(x.Quo(x, m[i][p]))
		}
		basis = append(basis, v)
	}
	return basis
}

// Equation writes a solution with the negative numbers on the left side.
func Equation(names []string, v []*big.Int) string {
	var side [2][]string
	for i, x := range v {
		if x.Sign() == 0 {
			continue
		}
		t := names[i]
		if n := new(big.Int).Abs(x); n.Cmp(big.NewInt(1)) != 0 {
			t = n.String() + " " + t
		}
		k := 0
		if x.Sign() > 0 {
			k = 1
		}
		side[k] = append(side[k], t)
	}
	return strings.Join(side[0], " + ") + " -> " + strings.Join(side[1], " + ")
}

// Balance does all of it for a list of formulas.
func Balance(names []string) (rows []string, a [][]int64, basis [][]*big.Int, err error) {
	var list []Species
	for _, n := range names {
		s, err := Parse(n)
		if err != nil {
			return nil, nil, nil, err
		}
		list = append(list, s)
	}
	rows, a = Matrix(list)
	return rows, a, Kernel(a), nil
}
