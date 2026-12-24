/* F7, chapter 10: the sum of the orbital 2a1 of methane and of the three 1t2, each with the sign that you choose; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("four-bonds-from-one-and-three", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 0, 0], [0.63, 0.63, 0.63], [-0.63, -0.63, 0.63], [0.63, -0.63, -0.63], [-0.63, 0.63, -0.63]], SIGN = [[1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]];
  function shares(v) { return [0, 1, 2, 3].map(function (j) { return (1 + v.x * SIGN[0][j] + v.y * SIGN[1][j] + v.z * SIGN[2][j]) / 4; }); }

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
  var FILL = { "1": "#1D4ED8", "-1": "#CBD5E1" }, EDGE = { "1": "#1E3A8A", "-1": "#64748B" }, MARK = { "1": "#FFFFFF", "-1": "#1F2937" };
  function skin(s) { return 'fill="' + FILL[s] + '" fill-opacity="0.86" stroke="' + EDGE[s] + '" stroke-width="1.2"'; }
  function mark(x, y, s, t) {                                   // a plus or a minus as lines
    return '<path d="M' + t.f2(x - 4.5) + " " + t.f2(y) + "L" + t.f2(x + 4.5) + " " + t.f2(y) + (s > 0 ? "M" + t.f2(x) + " " + t.f2(y - 4.5) + "L" + t.f2(x) + " " + t.f2(y + 4.5) : "") + '" stroke="' + MARK[s] + '" stroke-width="1.7" fill="none"/>';
  }
  function puff(p, r, s, o, t) {                                // a round cloud; its sign stands higher than the dot of the atom
    var a = S.place(p, o), k = r * o.scale * a.f;
    return { z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(k) + '" ' + skin(s) + "/>" + (k > 9 ? mark(a.x, a.y - 0.5 * k, s, t) : "") };
  }
  function drop(base, way, length, s, wide, o, t) {             // one half of a p cloud: a drop that starts at the atom
    var n = Math.hypot(way[0], way[1], way[2]), r = wide * length, a = S.place(base, o), look = skin(s), svg;
    var b = S.place(base.map(function (x, i) { return x + (length - r) * way[i] / n; }), o), k = r * o.scale * b.f, x = b.x - a.x, y = b.y - a.y, d = Math.hypot(x, y);
    if (d <= 1.02 * k) svg = '<circle cx="' + t.f2(b.x) + '" cy="' + t.f2(b.y) + '" r="' + t.f2(k) + '" ' + look + "/>";
    else {
      var q = (d * d - k * k) / (d * d), h = k * Math.sqrt(d * d - k * k) / (d * d);
      svg = '<path d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(a.x + q * x - h * y) + " " + t.f2(a.y + q * y + h * x) + "A" + t.f2(k) + " " + t.f2(k) + " 0 1 0 " + t.f2(a.x + q * x + h * y) + " " + t.f2(a.y + q * y - h * x) + 'Z" stroke-linejoin="round" ' + look + "/>";
    }
    return { z: b.z, svg: svg + mark(b.x, b.y, s, t) };
  }
  function frame(places, f, o, t) {                             // sticks from the first atom to the others, and a dot on each atom
    var out = [], p = places.map(f);
    p.forEach(function (q, i) {
      var c = ring(q, 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
      c.z += 6;
      out.push(c);
      if (i) out = out.concat(seg(p[0], q, o, t, 'stroke="#94A3B8" stroke-width="3"'));
    });
    return out;
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = shares(v), n = Math.abs(v.x) + Math.abs(v.y) + Math.abs(v.z);
      return { one: a[0], two: a[1], three: a[2], four: a[3], say: n === 0 ? "none" : n < 3 ? "few" : v.x * v.y * v.z > 0 ? "bond" : "gap" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 80 }, w = [v.y, v.z, v.x], n = Math.abs(v.x) + Math.abs(v.y) + Math.abs(v.z), pieces = frame(PLACES, function (p) { return p; }, o, t);
      shares(v).forEach(function (x, j) {
        var p = PLACES[j + 1];
        if (x) pieces.push(puff(p, 0.44 * Math.sqrt(Math.abs(x)), x > 0 ? 1 : -1, o, t));
        pieces.push(word(p.map(function (y) { return 1.52 * y; }), j + 1, o, t, 0, 4));
      });
      if (n === 0) pieces.push(puff([0, 0, 0], 0.5, 1, o, t));
      else pieces.push(drop([0, 0, 0], w, 1.15, 1, 0.33, o, t), drop([0, 0, 0], w.map(function (x) { return -x; }), [0, 0.8, 0.7, 0.55][n], -1, 0.36, o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
