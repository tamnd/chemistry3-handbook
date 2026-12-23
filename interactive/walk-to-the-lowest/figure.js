/* P4, chapter 3: a curve through run 26 that the reader moves, and the sum of the squares of its gaps; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("walk-to-the-lowest", (function () {

  var W = 460, H = 226;
  var T = [3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 22, 26, 30, 38];              // min, run 26 of 1921
  var C = [258.4, 236.3, 215.4, 196.1, 179.4, 163.3, 148.5, 135.6, 113.5, 94.9, 79.1, 65.4, 45.6, 32, 22.3, 11.3];  // mmHg, what is left

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex, extra) { return '<circle r="' + r.toFixed(2) + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"' + (extra || "") + "/>"; }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick
  function plane(out, box, xs, ys, xname, yname, t, digits) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, digits || 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, curve: function (f, a, b, hex, w) {
      var pts = [], i, x;
      for (i = 0; i <= 120; i++) { x = a + (b - a) * i / 120; pts.push(t.f2(X(x)) + "," + t.f2(Y(f(x)))); }
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
    } };
  }

  function Q(k, c0) { return T.reduce(function (s, t, i) { var r = C[i] - c0 * Math.exp(-k * t); return s + r * r; }, 0); }
  // the closed line Q = level in the map: at each k the two c0 where the parabola in c0 has this height
  function ring(level, g, t) {
    var up = [], down = [], i, k, ee, ce, c0, h;
    for (i = 0; i <= 600; i++) {
      k = 0.07 + 0.045 * i / 600; ee = 0; ce = 0;
      T.forEach(function (x, j) { var e = Math.exp(-k * x); ee += e * e; ce += C[j] * e; });
      c0 = ce / ee; h = (level - Q(k, c0)) / ee;
      if (h > 0) { h = Math.sqrt(h); up.push(t.f2(g.X(k)) + "," + t.f2(g.Y(c0 + h))); down.unshift(t.f2(g.X(k)) + "," + t.f2(g.Y(c0 - h))); }
    }
    return '<polygon fill-opacity="0.16" stroke-width="0.8" ' + ink("stroke", "#86198F") + ' fill="#86198F" points="' + up.concat(down).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = Q(v.k, v.c0);
      return { q: q, gap: Math.sqrt(q / T.length), say: q < 5 ? "low" : q < 60 ? "near" : q < 1000 ? "valley" : "high" };
    },
    draw: function (v, m, t) {
      var out = [], f, g;
      function s(x) { return v.c0 * Math.exp(-v.k * x); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [42, 26, 218, 184], [0, 10, 20, 30, 40], [0, 100, 200, 300, 400], '<tspan class="it">t</tspan> (min)', '<tspan class="it">c</tspan> (mmHg)', t);
      T.forEach(function (x, i) { out.push(line("", f.X(x), f.Y(C[i]), f.X(x), f.Y(s(x)), ' stroke-width="2.4" ' + ink("stroke", "#BE123C"))); });
      out.push(f.curve(s, 0, 40, "#86198F", 1.8));
      T.forEach(function (x, i) { out.push(dot(f.X(x), f.Y(C[i]), 2.4, "#1D4ED8")); });
      g = plane(out, [290, 26, 436, 184], [0.07, 0.08, 0.09, 0.1, 0.11], [310, 330, 350, 370], '<tspan class="it">k</tspan> (1/min)', '<tspan class="it">c</tspan>₀ (mmHg)', { num: function (x, d) { return x < 1 ? t.num(x, 2) : t.num(x, 0); }, f2: t.f2 });
      [500, 150, 30].forEach(function (level) { out.push(ring(level, g, t)); });
      out.push(dot(g.X(v.k), g.Y(v.c0), 4.5, "#0F6868"));
      return out.join("");
    },
  };
})());
