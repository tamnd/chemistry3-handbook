/* P4, chapter 3: the fit of run 26 with the end free or held, for a run that stops early; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("free-the-end", (function () {

  var W = 460, H = 226;
  var END = 331.3;                                                               // mmHg, the end of the paper
  var T = [3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 22, 26, 30, 38];              // min, run 26 of 1921
  var G = [72.9, 95, 115.9, 135.2, 151.9, 168, 182.8, 195.7, 217.8, 236.4, 252.2, 265.9, 285.7, 299.3, 309, 320];  // mmHg, what has reacted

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

  // y = E - A e with e = exp(-k t). For each k the best E and A have a formula. The best k is where the residuals and t e have no
  // more in common; it is found by halving an interval. The uncertainty of k comes from the part of A t e that E and A cannot imitate.
  function fit(m, free) {
    var t = T.slice(0, m), y = G.slice(0, m);
    function mean(u) { return free ? u.reduce(function (a, b) { return a + b; }, 0) / m : 0; }
    function dot2(u, w) { return u.reduce(function (a, b, i) { return a + b * w[i]; }, 0); }
    function off(u, e) {                                                         // what is left of u after e (and after a constant, when the end is free)
      var mu = mean(u), me = mean(e), eu = e.map(function (x) { return x - me; }), uu = u.map(function (x) { return x - mu; }), b = dot2(uu, eu) / dot2(eu, eu);
      return { r: uu.map(function (x, i) { return x - b * eu[i]; }), b: b, a: mu - b * me };
    }
    function at(k) {
      var e = t.map(function (x) { return Math.exp(-k * x); }), z = free ? y : y.map(function (x) { return x - END; });
      var F = off(z, e), te = t.map(function (x, i) { return x * e[i]; });
      return { k: k, A: -F.b, E: free ? F.a : END, r: F.r, g: dot2(F.r, te), te: off(te, e).r };
    }
    var lo = 0.03, hi = 0.2, i, mid, F, s2;
    for (i = 0; i < 60; i++) { mid = (lo + hi) / 2; if ((at(mid).g > 0) === (at(lo).g > 0)) { lo = mid; } else { hi = mid; } }
    F = at((lo + hi) / 2); s2 = dot2(F.r, F.r) / (m - (free ? 3 : 2));
    return { k: F.k, E: F.E, A: F.A, u: Math.sqrt(s2 / dot2(F.te, F.te)) / F.A };
  }
  function count(T0) { return T.filter(function (x) { return x <= T0; }).length; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F = fit(count(v.T), v.free === 1);
      return { k: F.k, u: F.u, E: F.E, say: v.free === 1 ? (F.u > 0.001 ? "wide" : "enough") : "held" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = count(v.T), f, g, both = [fit(n, true), fit(n, false)];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [42, 26, 226, 184], [0, 10, 20, 30, 40], [0, 100, 200, 300, 400], '<tspan class="it">t</tspan> (min)', '<tspan class="it">x</tspan> (mmHg)', t);
      out.push(line("ref", f.X(0), f.Y(END), f.X(40), f.Y(END)));
      var now = both[v.free === 1 ? 0 : 1], hex = v.free === 1 ? "#BE123C" : "#0F6868";
      out.push(f.curve(function (x) { return Math.max(0, now.E - now.A * Math.exp(-now.k * x)); }, 0, 40, hex, 1.8));
      T.forEach(function (x, i) { out.push(i < n ? dot(f.X(x), f.Y(G[i]), 3, "#1D4ED8") : dot(f.X(x), f.Y(G[i]), 1.8, "#9CA3AF")); });
      g = plane(out, [276, 60, 436, 184], [0.08, 0.09, 0.1], [0, 1], '<tspan class="it">k</tspan> (1/min)', "", { num: function (x) { return x < 0.5 && x > 0 ? t.num(x, 2) : ""; }, f2: t.f2 });
      both.forEach(function (F, i) {
        var y = i ? 156 : 106, c = i ? "#0F6868" : "#BE123C", on = (i === 0) === (v.free === 1), a = Math.max(0.08, F.k - F.u), b = Math.min(0.1, F.k + F.u);
        out.push('<g opacity="' + (on ? 1 : 0.35) + '">' + line("", g.X(a), y, g.X(b), y, ' stroke-width="2.4" ' + ink("stroke", c)) + dot(g.X(F.k), y, 4, c) + "</g>");
        out.push(text("lab", 280, y - 14, i ? (vi ? "giữ giá trị cuối ở " : "end held at ") + t.num(END, 1) : vi ? "thả giá trị cuối" : "end free", "start"));
      });
      return out.join("");
    },
  };
})());
