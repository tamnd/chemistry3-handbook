/* F7, chapter 11: four clouds across the bonds round the orbital xy, with signs that you choose; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("the-fitting-side-clouds", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  var NAME = ["<tspan font-style='italic'>xy</tspan>", "<tspan font-style='italic'>xz</tspan>", "<tspan font-style='italic'>yz</tspan>", "<tspan font-style='italic'>x² − y²</tspan>", "<tspan font-style='italic'>z²</tspan>"];
  function four(v) {                                            // place, direction and sign of the four clouds
    return [[[0, 0, 1], [1, 0, 0], v.a], [[0, 0, -1], [1, 0, 0], -v.a], [[1, 0, 0], [0, 0, 1], v.b], [[-1, 0, 0], [0, 0, 1], -v.b]];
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
  var LEAF = [[[1, 0, 1], [-1, 0, 1]], [[0, 1, 1], [0, -1, 1]], [[1, 1, 0], [1, -1, 0]], [[0, 0, 1], [1, 0, 0]], [[0, 1, 0]]];
  function hull(a) {                                            // the outline of a crowd of points
    var c = function (o, p, q) { return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0]); };
    function half(list) {
      var out = [];
      list.forEach(function (p) {
        while (out.length > 1 && c(out[out.length - 2], out[out.length - 1], p) <= 0) out.pop();
        out.push(p);
      });
      return out.slice(0, -1);
    }
    a.sort(function (p, q) { return p[0] - q[0] || p[1] - q[1]; });
    return half(a).concat(half(a.slice().reverse()));
  }
  function dcloud(k, f, length, o, t) {                         // four leaves, or two leaves and a ring, after the move f
    var out = [], pts = [], i, j, b, c, r = 0.13 * length;
    LEAF[k - 1].forEach(function (w, n) {
      [1, -1].forEach(function (e) { out.push(drop([0, 0, 0], f(w.map(function (x) { return e * x; })), length, n ? -1 : 1, 0.27, o, t)); });
    });
    if (k === 5) {
      for (i = 0; i < 24; i++) {
        b = i * Math.PI / 12;
        c = S.place(f([0.42 * length * Math.cos(b), 0, 0.42 * length * Math.sin(b)]), o);
        for (j = 0; j < 12; j++) pts.push([c.x + r * o.scale * Math.cos(j * Math.PI / 6), c.y + r * o.scale * Math.sin(j * Math.PI / 6)]);
      }
      out.push({ z: -0.02, svg: '<path d="M' + hull(pts).map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join("L") + 'Z" ' + skin(-1) + "/>" });
    }
    return out;
  }
  function slope(k, p, w) {                                     // how fast the d orbital k grows when one goes from p in the direction w
    var d = 1e-5, at = function (s) { return p.map(function (x, i) { return x + s * w[i]; }); };
    return (value(k, at(d)) - value(k, at(-d))) / (2 * d);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = 0;
      four(v).forEach(function (c) { s += c[2] * slope(1, c[0], c[1]); });
      s = Math.round(s / Math.sqrt(3) * 1e6) / 1e6;
      return { overlap: 25 * s, say: v.a === 0 && v.b === 0 ? "none" : s === 4 ? "fit" : s === -4 ? "turned" : s === 0 ? "cancel" : "half" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 74 }, pieces = edges(PLACES, o, t).concat(sticks(PLACES, o, t), dcloud(1, function (p) { return p; }, 0.78, o, t), letters(1.42, o, t), [title(NAME[0])]);
      PLACES.slice(0, 2).forEach(function (p) { pieces.push(ball(p, 0.12, o, t, true)); });
      four(v).forEach(function (c) {
        if (c[2] === 0) pieces.push(ball(c[0], 0.12, o, t, true));
        else pieces.push(drop(c[0], c[1], 0.5, c[2], 0.36, o, t), drop(c[0], c[1].map(function (x) { return -x; }), 0.5, -c[2], 0.36, o, t));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
