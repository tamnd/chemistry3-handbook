/* F7, chapter 12: the energy of a slope and a spring, with the shape of the octahedron; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("slope-and-spring", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  function energy(v, q) { return -v.a * Math.abs(q) + v.k * q * q / 2; }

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
  function note(x, y, text, t, fill) { return { z: 95, svg: '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle"' + (fill ? ' style="fill:' + fill + '"' : "") + ">" + text + "</text>" }; }
  function plot(x, y, X, Y, names, t) {                         // two axes in the picture: x and y are the ends in the picture, X and Y the ends of the scales
    function p(a, b) { return [x[0] + (x[1] - x[0]) * (a - X[0]) / (X[1] - X[0]), y[0] + (y[1] - y[0]) * (b - Y[0]) / (Y[1] - Y[0])]; }
    function at(q) { return t.f2(q[0]) + " " + t.f2(q[1]); }
    var o = p(X[0], 0), u = p(X[1], 0), l = p(0, Y[0]), h = p(0, Y[1]);
    p.pieces = [{ z: -60, svg: '<path d="M' + at(o) + "L" + at(u) + "M" + at([u[0] - 6, u[1] - 3.5]) + "L" + at(u) + "L" + at([u[0] - 6, u[1] + 3.5]) + "M" + at(l) + "L" + at(h) + "M" + at([h[0] - 3.5, h[1] + 6]) + "L" + at(h) + "L" + at([h[0] + 3.5, h[1] + 6]) + '" fill="none" stroke="#64748B" stroke-width="1.3"/>' },
      note(u[0] - 3, u[1] + 17, names[0], t), note(h[0] + 13, h[1] + 7, names[1], t)];
    p.curve = function (f, look) {                              // the curve of f, where it lies between the ends of the scales
      var d = "", pen = false, i, a, b;
      for (i = 0; i <= 160; i++) {
        a = X[0] + (X[1] - X[0]) * i / 160;
        b = f(a);
        if (b < Y[0] || b > Y[1]) { pen = false; continue; }
        d += (pen ? "L" : "M") + at(p(a, b));
        pen = true;
      }
      return { z: -50, svg: '<path d="' + (d || "M" + at(p(0, 0))) + '" fill="none" ' + look + "/>" };
    };
    p.dot = function (a, b, r, look) { var q = p(a, Math.max(Y[0], Math.min(Y[1], b))); return { z: -40, svg: '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="' + r + '" ' + look + "/>" }; };
    return p;
  }
  function ball(p, r, o, t, pale) {                             // a ligand
    return ring(p, r, o, t, pale ? 'fill="#FBF3DD" stroke="#D6B878" stroke-width="1.2"' : 'fill="#F3C97A" stroke="#A16207" stroke-width="1.5"');
  }
  function core(p, o, t) { var a = ring(p, 0.15, o, t, 'fill="#94A3B8" stroke="#1F2937" stroke-width="1.5"'); a.z += 0.1; return a; }  // the metal
  function sticks(places, o, t) {                               // from the metal to the ligands, behind the clouds
    var out = [], c = ring([0, 0, 0], 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
    places.forEach(function (p) { out = out.concat(seg([0, 0, 0], p, o, t, 'stroke="#94A3B8" stroke-width="2.6"')); });
    out.forEach(function (q) { q.z -= 0.35; });
    c.z = 6;
    return out.concat([c]);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { place: v.a / v.k, gain: v.a * v.a / (2 * v.k), energy: Math.round(1e9 * energy(v, v.q)) / 1e9 + 0,
        say: v.a === 0 ? "none" : v.q === 0 ? "peak" : Math.abs(Math.abs(v.q) - v.a / v.k) < 0.026 ? "valley" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 78, cy: 145, scale: 42 }, a = PLACES.map(function (p) { return p.map(function (x) { return x * (1 + (p[1] ? 0.24 : -0.12) * v.q); }); });
      var p = plot([165, 385], [270, 24], [-1.55, 1.55], [-2.35, 1.3], ["<tspan font-style='italic'>q</tspan>", "<tspan font-style='italic'>E</tspan>"], t), pieces = p.pieces.concat(sticks(a, o, t), [core([0, 0, 0], o, t)], a.map(function (x) { return ball(x, 0.18, o, t); }));
      pieces.push(p.curve(function (q) { return v.k * q * q / 2; }, 'stroke="#0D9488" stroke-width="1.4" stroke-dasharray="6 4"'), p.curve(function (q) { return -v.a * Math.abs(q); }, 'stroke="#B45309" stroke-width="1.4" stroke-dasharray="6 4"'),
        p.curve(function (q) { return energy(v, q); }, 'stroke="#1D4ED8" stroke-width="2.8"'), p.dot(v.q, energy(v, v.q), 6, 'fill="#BE123C" stroke="#fff" stroke-width="1.5"'));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
