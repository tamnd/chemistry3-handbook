/* F7, chapter 3: one spiral of the chain Si-O-Si-O in quartz, before and after the inversion, with a dot that climbs over the silicon atoms; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("quartz-without-a-centre", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var ATOMS = [["Si", -1.1547, -3.6034, -0.8368], ["O", 0.2973, -2.9615, -1.0726], ["Si", 1.3021, -1.8017, -0.5815], ["O", 0.7803, -1.1598, 0.7937], ["Si", -0.1474, 0, 1.4184], ["O", -1.0775, 0.6419, 0.2789], ["Si", -1.1547, 1.8017, -0.8368], ["O", 0.2973, 2.4436, -1.0726], ["Si", 1.3021, 3.6034, -0.5815]];
  var SILICON = [0, 2, 4, 6, 8], STEP = 1.801706, HAND = -1;

  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var hand = v.flip ? -HAND : HAND;
      return { high: v.step * STEP, by: 120 * v.step * hand, say: hand > 0 ? "right" : "left" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 150, scale: 25 }, k = v.flip ? -1 : 1, bonds = ATOMS.slice(1).map(function (a, i) { return [i, i + 1, 1]; }), mark;
      var now = ATOMS.map(function (a) { return [a[0], k * a[1], k * a[2], k * a[3]]; });
      var pieces = axis([0, 1, 0], 4.6, 3, o, t, false, BLUE);
      bonds.forEach(function (b) { pieces = pieces.concat(seg(now[b[0]].slice(1), now[b[1]].slice(1), o, t, 'stroke="#334155" stroke-width="4"')); });
      now.forEach(function (a) { var c = ring(a.slice(1), a[0] === "Si" ? 0.42 : 0.3, o, t, 'stroke="#333" fill="' + (a[0] === "Si" ? "#D9CDA9" : "#C30503") + '"'); c.z += 0.1; pieces.push(c); });
      mark = now[SILICON[v.flip ? SILICON.length - 1 - v.step : v.step]].slice(1);
      pieces.push(ring(mark, 0.62, o, t, 'fill="none" stroke="#BE123C" stroke-width="3"'));
      pieces[pieces.length - 1].z += 0.4;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
