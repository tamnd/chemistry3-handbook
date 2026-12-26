/* F7, chapter 11: a mixture of the orbitals z² and x² − y², and the shares of the six ligands; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("strength-of-any-mixture", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  function pairs(f) {                                           // the shares of the ligands on z, on x and on y, and their sum
    var a = [[0, 1, 0], [0, 0, 1], [1, 0, 0]].map(function (p) { return 2 * Math.pow(f(p), 2); });
    return { z: a[0], x: a[1], y: a[2], sum: a[0] + a[1] + a[2] };
  }
  function mixture(v) {
    var c = Math.cos(v.mix * Math.PI / 180), s = Math.sin(v.mix * Math.PI / 180);
    return function (p) { return c * value(5, p) + s * value(4, p); };
  }
  function surface(f, size, o, t) {                             // small tiles; the pole stands on the upright axis
    var out = [], i, j, m = 18, n = 30;
    function at(a, b) {
      var p = [Math.sin(a) * Math.sin(b), Math.cos(a), Math.sin(a) * Math.cos(b)], r = size * Math.abs(f(p));
      return S.place(p.map(function (x) { return r * x; }), o);
    }
    for (i = 0; i < m; i++) {
      for (j = 0; j < n; j++) {
        var a = i * Math.PI / m, b = 2 * j * Math.PI / n, da = Math.PI / m, db = 2 * Math.PI / n, q = [at(a, b), at(a + da, b), at(a + da, b + db), at(a, b + db)];
        var s = f([Math.sin(a + da / 2) * Math.sin(b + db / 2), Math.cos(a + da / 2), Math.sin(a + da / 2) * Math.cos(b + db / 2)]) > 0 ? 1 : -1;
        out.push({ z: (q[0].z + q[1].z + q[2].z + q[3].z) / 4, svg: '<path d="M' + q.map(function (c) { return t.f2(c.x) + " " + t.f2(c.y); }).join("L") + 'Z" fill="' + FILL[s] + '" stroke="' + EDGE[s] + '" stroke-width="0.4"/>' });
      }
    }
    return out;
  }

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
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function title(text) { return { z: 99, svg: '<text class="lab" x="14" y="24" style="font-size:15px">' + text + "</text>" }; }
  function ball(p, r, o, t, pale) {                             // a ligand
    return ring(p, r, o, t, pale ? 'fill="#FBF3DD" stroke="#D6B878" stroke-width="1.2"' : 'fill="#F3C97A" stroke="#A16207" stroke-width="1.5"');
  }
  function sticks(places, o, t) {                               // from the metal to the ligands, behind the clouds
    var out = [], c = ring([0, 0, 0], 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
    places.forEach(function (p) { out = out.concat(seg([0, 0, 0], p, o, t, 'stroke="#94A3B8" stroke-width="2.6"')); });
    out.forEach(function (q) { q.z -= 0.35; });
    c.z = 6;
    return out.concat([c]);
  }
  function edges(places, o, t) {                                // the twelve edges of the octahedron
    var out = [];
    places.forEach(function (p, i) {
      places.slice(i + 1).forEach(function (q) { if (Math.abs(p[0] * q[0] + p[1] * q[1] + p[2] * q[2]) < 0.01) out = out.concat(seg(p, q, o, t, 'stroke="#CBD5E1" stroke-width="1.3"')); });
    });
    out.forEach(function (q) { q.z -= 2; });
    return out;
  }
  function letters(r, o, t) {                                   // the names of the axes at their plus ends
    return [["x", [0, 0, r]], ["y", [r, 0, 0]], ["z", [0, r, 0]]].map(function (a) { var w = word(a[1], "<tspan font-style='italic'>" + a[0] + "</tspan>", o, t, a[0] === "x" ? 9 : 0, a[0] === "x" ? 11 : 4); w.z = 90; return w; });
  }
  function value(k, p) {                                        // the d orbital k in the direction p, with 1 at the end of a long lobe of z²
    var x = p[2], y = p[0], z = p[1], w = Math.sqrt(3), n = x * x + y * y + z * z;
    return [w * x * y, w * x * z, w * y * z, w / 2 * (x * x - y * y), (2 * z * z - x * x - y * y) / 2][k - 1] / n;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = pairs(mixture(v));
      a.say = v.mix % 30 ? "mix" : v.mix % 60 ? "four" : "axis";
      return a;
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 80 }, f = mixture(v);
      var pieces = edges(PLACES, o, t).concat(sticks(PLACES, o, t), PLACES.map(function (p) {
        var x = Math.pow(f(p), 2);
        return x > 1e-6 ? ball(p, 0.27 * Math.sqrt(x), o, t) : ring(p, 0.06, o, t, 'fill="#fff" stroke="#64748B" stroke-width="1.4"');
      }), surface(f, 0.74, o, t), letters(1.42, o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
