/* P4, chapter 3: one invented run, the best curve of an order, and what is left over; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("residual-reader", (function () {

  var W = 460, H = 250;
  var X = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40];                                  // min
  var Y = [88.8, 79.9, 68.8, 62.9, 54.6, 48.4, 45.1, 38.4, 33.9, 30.8, 27.8, 23.7, 21.6, 17.7, 16.2, 14.2, 11.7, 10, 8.6, 8.8];  // invented, order one

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex, extra) { return '<circle r="' + r.toFixed(2) + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"' + (extra || "") + "/>"; }
  function open(x, y, r, hex) { return '<circle fill="none" stroke-width="1.2" r="' + r + '" ' + ink("stroke", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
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

  function shape(n, q, t) { return n === 0 ? Math.max(0, 1 - q * t) : n === 1 ? Math.exp(-q * t) : 1 / (1 + q * t); }
  // the best curve c0 shape(q t) through the first m points: for each q the best c0 has a formula, and q is found by a finer and finer search
  function fit(n, m) {
    function best(q) {
      var ce = 0, ee = 0, s = 0, c0, i;
      for (i = 0; i < m; i++) { ce += Y[i] * shape(n, q, X[i]); ee += Math.pow(shape(n, q, X[i]), 2); }
      c0 = ce / ee;
      for (i = 0; i < m; i++) { s += Math.pow(Y[i] - c0 * shape(n, q, X[i]), 2); }
      return { q: q, c0: c0, Q: s };
    }
    var lo = 1e-4, hi = n === 0 ? 0.1 : 0.6, round, i, step, all, low;
    for (round = 0; round < 12; round++) {
      step = (hi - lo) / 40; all = []; low = 0;
      for (i = 0; i <= 40; i++) { all.push(best(lo + i * step)); if (all[i].Q < all[low].Q) { low = i; } }
      hi = lo + Math.min(40, low + 1) * step; lo = lo + Math.max(0, low - 1) * step;
    }
    return best((lo + hi) / 2);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = Math.round(v.T / 2), F = fit(v.n, m), s = Math.sqrt(F.Q / (m - 2));
      return { points: m, s: s, say: s < 2 ? (v.n === 1 ? "noise" : "hidden") : v.n === 1 ? "noise" : "pattern" };
    },
    draw: function (v, m, t) {
      var out = [], F = fit(v.n, m.points), f, g, i, vi = t.lang === "vi", r;
      function s(x) { return F.c0 * shape(v.n, F.q, x); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [42, 24, 440, 124], [0, 10, 20, 30, 40], [0, 50, 100], "", '<tspan class="it">c</tspan>', t);
      for (i = 0; s(i / 10) > 108; i++) {}                                         // the curve of order two starts above the picture
      out.push(f.curve(s, i / 10, v.T, "#B45309", 1.8));
      g = plane(out, [42, 158, 440, 214], [0, 10, 20, 30, 40], [-14, 0, 14], '<tspan class="it">t</tspan> (min)', vi ? "phần còn lại" : "left over", t);
      out.push(line("axis", 42, g.Y(0), 440, g.Y(0)));
      for (i = 0; i < X.length; i++) {
        if (i >= m.points) { out.push(open(f.X(X[i]), f.Y(Y[i]), 1.4, "#9CA3AF")); continue; }
        r = Math.max(-14, Math.min(14, Y[i] - s(X[i])));
        out.push(open(f.X(X[i]), f.Y(Y[i]), 3, "#1D4ED8"));
        out.push(line("", g.X(X[i]), g.Y(0), g.X(X[i]), g.Y(r), ' stroke-width="1.2" ' + ink("stroke", "#86198F")), open(g.X(X[i]), g.Y(r), 2.6, "#86198F"));
      }
      return out.join("");
    },
  };
})());
