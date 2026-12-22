// Package model is a crowd of hard discs in a box that react when they meet with enough energy. The command
// sims/P2/collide and the WebAssembly bundle of P2 run it.
//
// The motion is event-driven, as in sims/M1/collide of Physics 3.0: the discs move in straight lines to the next contact
// of a pair, and the pair bounces like smooth elastic balls. There is no time step. The box wraps around, so there are
// no walls. This version keeps a queue of the next events and a grid of cells, so the work for one collision does not
// grow with the number of discs.
//
// The units are nm, ps and u (1/1000 kg/mol), and then 1 u nm^2/ps^2 is 1 kJ/mol for one mole of discs.
//
// A crowd of hard discs is chaotic: a change of the last digit of one number gives another path after some collisions.
// Go may join x*y + z into one step on some processors, and it does not do so when the product is written float64(x*y).
// So each product here is written in that way, and the path uses only + - * / and the square root. Then a seed gives the
// same path on each machine and in the page.
package model

import (
	"errors"
	"math"
	"math/rand/v2"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// R is the gas constant in kJ/(mol K).
const R = 8.31446261815324e-3

var errArgs = errors.New("bad arguments")

// Box is a crowd of N equal discs.
type Box struct {
	N      int
	L      float64 // side of the box, nm
	Radius float64 // nm
	Mass   float64 // u
	T      float64 // the temperature in K that the energy of the crowd belongs to
	Now    float64 // ps

	x, y, vx, vy []float64
	at           []float64 // the time of x and y of each disc
	turn         []uint32  // counts the collisions of a disc, so that old events in the queue can be known

	cells  int // the grid has cells x cells cells
	width  float64
	cx, cy []int
	in     [][]int32 // the discs of each cell
	queue  []event
}

// event is a contact of i and j at the time t, or, with j < 0, the step of i into the next cell.
type event struct {
	t      float64
	i, j   int32
	ti, tj uint32
}

// The steps to the four next cells, as j of an event.
const (
	toRight = -1 - iota
	toLeft
	toTop
	toBottom
)

// New puts n discs at random places that do not overlap. All start with the same speed in random directions, the total
// momentum is zero, and the kinetic energy is that of a gas at the temperature T, (n - 1) R T for a mole of such boxes: the
// collisions make the distribution of the speeds. Call Warm before you measure.
func New(n int, side, radius, mass, T float64, seed, run uint64) (*Box, error) {
	if n < 2 || !(side > 0 && radius > 0 && mass > 0 && T > 0) || math.IsInf(side+radius+mass+T, 0) {
		return nil, errArgs
	}
	if Cover(n, side, radius) > 0.4 || side < 6.01*radius {
		return nil, errors.New("the box is too full")
	}
	b := &Box{N: n, L: side, Radius: radius, Mass: mass, T: T}
	b.cells = min(int(side/(2*radius)), max(3, int(math.Sqrt(float64(n)))))
	b.width = side / float64(b.cells)
	b.in = make([][]int32, b.cells*b.cells)
	b.turn, b.at = make([]uint32, n), make([]float64, n)
	rng := stat.Rand(seed, run)
	for tries := 0; len(b.x) < n; tries++ {
		if tries > 10000*n {
			return nil, errors.New("no room for the discs")
		}
		x, y := float64(side*rng.Float64()), float64(side*rng.Float64())
		cx, cy := min(int(x/b.width), b.cells-1), min(int(y/b.width), b.cells-1)
		if b.free(x, y, cx, cy) {
			i := len(b.x)
			b.x, b.y, b.cx, b.cy = append(b.x, x), append(b.y, y), append(b.cx, cx), append(b.cy, cy)
			b.in[cy*b.cells+cx] = append(b.in[cy*b.cells+cx], int32(i))
		}
	}
	b.aim(rng)
	for i := range n {
		b.predict(i, 0, 0)
	}
	return b, nil
}

// Cover is the part of the area of the box under the discs.
func Cover(n int, side, radius float64) float64 {
	return float64(n) * math.Pi * radius * radius / (side * side)
}

func (b *Box) free(x, y float64, cx, cy int) bool {
	for dy := -1; dy <= 1; dy++ {
		for dx := -1; dx <= 1; dx++ {
			c, sx, sy := b.cell(cx+dx, cy+dy)
			for _, j := range b.in[c] {
				rx, ry := b.x[j]+sx-x, b.y[j]+sy-y
				if float64(rx*rx)+float64(ry*ry) < float64(4*b.Radius*b.Radius) {
					return false
				}
			}
		}
	}
	return true
}

// cell gives the number of a cell and the shift of its discs when the cell is on the other side of the box.
func (b *Box) cell(cx, cy int) (c int, sx, sy float64) {
	if cx < 0 {
		cx, sx = cx+b.cells, -b.L
	} else if cx >= b.cells {
		cx, sx = cx-b.cells, b.L
	}
	if cy < 0 {
		cy, sy = cy+b.cells, -b.L
	} else if cy >= b.cells {
		cy, sy = cy-b.cells, b.L
	}
	return cy*b.cells + cx, sx, sy
}

func (b *Box) aim(rng *rand.Rand) {
	var mx, my float64
	for range b.N {
		for {
			u, v := float64(2*rng.Float64())-1, float64(2*rng.Float64())-1
			if s := float64(u*u) + float64(v*v); s > 0.01 && s <= 1 {
				s = math.Sqrt(s)
				b.vx, b.vy = append(b.vx, u/s), append(b.vy, v/s)
				break
			}
		}
		mx += b.vx[len(b.vx)-1]
		my += b.vy[len(b.vy)-1]
	}
	sum := 0.0
	for i := range b.vx {
		b.vx[i] -= mx / float64(b.N)
		b.vy[i] -= my / float64(b.N)
		sum += float64(b.vx[i]*b.vx[i]) + float64(b.vy[i]*b.vy[i])
	}
	scale := math.Sqrt(float64(2*b.want()) / float64(b.Mass*sum))
	for i := range b.vx {
		b.vx[i] = float64(b.vx[i] * scale)
		b.vy[i] = float64(b.vy[i] * scale)
	}
}

// want is the kinetic energy of the crowd in kJ/mol: R T/2 for each of the 2n - 2 free directions.
func (b *Box) want() float64 { return float64(float64(b.N-1) * float64(R*b.T)) }

// Energy is the kinetic energy of all the discs now, in kJ/mol, and Momentum is their total momentum, in u nm/ps.
func (b *Box) Energy() float64 {
	sum := 0.0
	for i := range b.vx {
		sum += float64(b.vx[i]*b.vx[i]) + float64(b.vy[i]*b.vy[i])
	}
	return sum * b.Mass / 2
}

func (b *Box) Momentum() (px, py float64) {
	for i := range b.vx {
		px += float64(b.Mass * b.vx[i])
		py += float64(b.Mass * b.vy[i])
	}
	return px, py
}

// Speeds gives the speed of each disc in nm/ps.
func (b *Box) Speeds() []float64 {
	out := make([]float64, b.N)
	for i := range out {
		out[i] = math.Sqrt(float64(b.vx[i]*b.vx[i]) + float64(b.vy[i]*b.vy[i]))
	}
	return out
}

// Place gives the place of disc i now, from 0 to L.
func (b *Box) Place(i int) (x, y float64) {
	d := b.Now - b.at[i]
	return wrap(b.x[i]+float64(b.vx[i]*d), b.L), wrap(b.y[i]+float64(b.vy[i]*d), b.L)
}

func wrap(x, side float64) float64 {
	if x < 0 {
		return x + side
	}
	if x >= side {
		return x - side
	}
	return x
}

// Closest is the least distance between the centres of two discs now. It looks at each pair.
func (b *Box) Closest() float64 {
	least := math.Inf(1)
	for i := range b.N {
		xi, yi := b.Place(i)
		for j := range i {
			xj, yj := b.Place(j)
			dx, dy := math.Abs(xi-xj), math.Abs(yi-yj)
			least = math.Min(least, math.Hypot(math.Min(dx, b.L-dx), math.Min(dy, b.L-dy)))
		}
	}
	return least
}

// move brings disc i to the time now.
func (b *Box) move(i int, now float64) {
	d := now - b.at[i]
	b.x[i] += float64(b.vx[i] * d)
	b.y[i] += float64(b.vy[i] * d)
	b.at[i] = now
}

// contact is the time until i and j touch, from r and v, the place and the velocity of j seen from i, or +Inf.
func (b *Box) contact(rx, ry, vx, vy float64) float64 {
	rv := float64(rx*vx) + float64(ry*vy)
	if rv >= 0 {
		return math.Inf(1)
	}
	vv := float64(vx*vx) + float64(vy*vy)
	gap := float64(rx*rx) + float64(ry*ry) - float64(4*b.Radius*b.Radius)
	if gap <= 0 {
		return 0
	}
	d := float64(rv*rv) - float64(vv*gap)
	if d <= 0 {
		return math.Inf(1)
	}
	return gap / (math.Sqrt(d) - rv)
}

// predict puts the next events of disc i in the queue. After a step into a new cell, (dx, dy) is that step, and only the
// three cells in front are new; after a collision it is (0, 0), and all nine cells count.
func (b *Box) predict(i, dx, dy int) {
	x, y, vx, vy, now := b.x[i], b.y[i], b.vx[i], b.vy[i], b.at[i]
	for sy := -1; sy <= 1; sy++ {
		for sx := -1; sx <= 1; sx++ {
			if (dx != 0 && sx != dx) || (dy != 0 && sy != dy) {
				continue
			}
			c, ox, oy := b.cell(b.cx[i]+sx, b.cy[i]+sy)
			for _, k := range b.in[c] {
				j := int(k)
				if j == i {
					continue
				}
				d := now - b.at[j]
				t := b.contact(b.x[j]+float64(b.vx[j]*d)+ox-x, b.y[j]+float64(b.vy[j]*d)+oy-y, b.vx[j]-vx, b.vy[j]-vy)
				if !math.IsInf(t, 1) {
					b.push(event{now + t, int32(i), k, b.turn[i], b.turn[j]})
				}
			}
		}
	}
	t, to := math.Inf(1), int32(0)
	try := func(d float64, way int32) {
		if d = math.Max(0, d); d < t {
			t, to = d, way
		}
	}
	if vx > 0 {
		try((float64(float64(b.cx[i]+1)*b.width)-x)/vx, toRight)
	} else if vx < 0 {
		try((float64(float64(b.cx[i])*b.width)-x)/vx, toLeft)
	}
	if vy > 0 {
		try((float64(float64(b.cy[i]+1)*b.width)-y)/vy, toTop)
	} else if vy < 0 {
		try((float64(float64(b.cy[i])*b.width)-y)/vy, toBottom)
	}
	if to != 0 {
		b.push(event{now + t, int32(i), to, b.turn[i], 0})
	}
}

// Hit is a collision: the two discs, and the energy along the line of centres, m v^2/4 for the speed v at which they come
// together, in kJ/mol.
type Hit struct {
	I, J   int
	Energy float64
}

// Next runs to the next collision and makes it. When there is none up to the time end, the box stops at end and ok is
// false.
func (b *Box) Next(end float64) (h Hit, ok bool) {
	for {
		if len(b.queue) == 0 || b.queue[0].t > end {
			b.Now = math.Max(b.Now, end)
			return Hit{}, false
		}
		e := b.pop()
		i := int(e.i)
		if e.ti != b.turn[i] || (e.j >= 0 && e.tj != b.turn[e.j]) {
			continue // one of them met another disc before
		}
		b.Now = math.Max(b.Now, e.t)
		b.move(i, b.Now)
		if e.j < 0 {
			b.step(i, int(e.j))
			continue
		}
		j := int(e.j)
		b.move(j, b.Now)
		energy := b.bounce(i, j)
		b.turn[i]++
		b.turn[j]++
		b.predict(i, 0, 0)
		b.predict(j, 0, 0)
		return Hit{i, j, energy}, true
	}
}

// bounce changes the velocities: equal discs exchange the parts of their velocities along the line of centres.
func (b *Box) bounce(i, j int) float64 {
	rx, ry := near(b.x[j]-b.x[i], b.L), near(b.y[j]-b.y[i], b.L)
	r := math.Sqrt(float64(rx*rx) + float64(ry*ry))
	rx, ry = rx/r, ry/r
	v := float64(rx*(b.vx[j]-b.vx[i])) + float64(ry*(b.vy[j]-b.vy[i]))
	b.vx[i] += float64(v * rx)
	b.vy[i] += float64(v * ry)
	b.vx[j] -= float64(v * rx)
	b.vy[j] -= float64(v * ry)
	return b.Mass * float64(v*v) / 4
}

func near(d, side float64) float64 {
	if d > side/2 {
		return d - side
	}
	if d < -side/2 {
		return d + side
	}
	return d
}

// step moves disc i into the next cell.
func (b *Box) step(i, way int) {
	old := b.cy[i]*b.cells + b.cx[i]
	list := b.in[old]
	for k, d := range list {
		if int(d) == i {
			list[k] = list[len(list)-1]
			b.in[old] = list[:len(list)-1]
			break
		}
	}
	dx, dy := 0, 0
	switch way {
	case toRight:
		dx = 1
		b.cx[i]++
		b.x[i] = float64(float64(b.cx[i]) * b.width)
		if b.cx[i] == b.cells {
			b.cx[i], b.x[i] = 0, 0
		}
	case toLeft:
		dx = -1
		b.x[i] = float64(float64(b.cx[i]) * b.width)
		b.cx[i]--
		if b.cx[i] < 0 {
			b.cx[i], b.x[i] = b.cells-1, b.L
		}
	case toTop:
		dy = 1
		b.cy[i]++
		b.y[i] = float64(float64(b.cy[i]) * b.width)
		if b.cy[i] == b.cells {
			b.cy[i], b.y[i] = 0, 0
		}
	case toBottom:
		dy = -1
		b.y[i] = float64(float64(b.cy[i]) * b.width)
		b.cy[i]--
		if b.cy[i] < 0 {
			b.cy[i], b.y[i] = b.cells-1, b.L
		}
	}
	c := b.cy[i]*b.cells + b.cx[i]
	b.in[c] = append(b.in[c], int32(i))
	b.predict(i, dx, dy)
}

// Warm makes a number of collisions for each disc, so that the crowd forgets its start, and then sets the clock to 0.
func (b *Box) Warm(each int) {
	for range each * b.N / 2 { // one collision has two discs
		if _, ok := b.Next(math.Inf(1)); !ok {
			break
		}
	}
	for i := range b.at {
		b.at[i] -= b.Now
	}
	for k := range b.queue {
		b.queue[k].t -= b.Now
	}
	b.Now = 0
}

// push and pop keep the queue as a heap with the first event at the front. Two events at the same time are in the order of
// their discs, so that the path does not depend on the history of the heap.
func (e event) before(f event) bool {
	if e.t != f.t {
		return e.t < f.t
	}
	if e.i != f.i {
		return e.i < f.i
	}
	return e.j < f.j
}

func (b *Box) push(e event) {
	q := append(b.queue, e)
	k := len(q) - 1
	for k > 0 {
		up := (k - 1) / 2
		if !e.before(q[up]) {
			break
		}
		q[k] = q[up]
		k = up
	}
	q[k] = e
	b.queue = q
}

func (b *Box) pop() event {
	q := b.queue
	first, last := q[0], q[len(q)-1]
	q = q[:len(q)-1]
	b.queue = q
	k := 0
	for {
		c := 2*k + 1
		if c >= len(q) {
			break
		}
		if c+1 < len(q) && q[c+1].before(q[c]) {
			c++
		}
		if !q[c].before(last) {
			break
		}
		q[k] = q[c]
		k = c
	}
	if len(q) > 0 {
		q[k] = last
	}
	return first
}
