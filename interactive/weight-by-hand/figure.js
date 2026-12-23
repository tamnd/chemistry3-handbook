/* P4, chapter 3: a line through ln c of run 26 with weights that the reader sets; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("weight-by-hand", (function () {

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

  function fit(p) {                                                              // the line a + b t through ln c with the weights c^p
    var s = 0, x = 0, y = 0, xx = 0, xy = 0;
    T.forEach(function (t, i) { var w = Math.pow(C[i] / C[0], p), l = Math.log(C[i]); s += w; x += w * t; y += w * l; xx += w * t * t; xy += w * t * l; });
    var b = (s * xy - x * y) / (s * xx - x * x);
    return { a: (y - b * x) / s, b: b };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = 0, six = 0;
      C.forEach(function (c, i) { var w = Math.pow(c / C[0], v.p); all += w; if (i < 6) six += w; });
      return { k: -fit(v.p).b, six: 100 * six / all, say: v.p < 1.5 ? "equal" : v.p > 2.5 ? "heavy" : "earned" };
    },
    draw: function (v, m, t) {
      var out = [], L = fit(v.p), f, g;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 228, 184], [0, 10, 20, 30, 40], [2, 3, 4, 5, 6], '<tspan class="it">t</tspan> (min)', 'ln <tspan class="it">c</tspan>', t);
      out.push(line("", f.X(0), f.Y(L.a), f.X(39.5), f.Y(L.a + 39.5 * L.b), ' stroke-width="1.6" ' + ink("stroke", "#86198F")));
      T.forEach(function (x, i) { out.push(dot(f.X(x), f.Y(Math.log(C[i])), Math.max(0.9, 6 * Math.pow(C[i] / C[0], v.p / 2)), "#1D4ED8", ' fill-opacity="0.75"')); });
      g = plane(out, [312, 26, 440, 184], [0, 1, 2, 3, 4], [0.09, 0.091, 0.092], '<tspan class="it">p</tspan>', '<tspan class="it">k</tspan> (1/min)', t, 3);
      out.push(g.curve(function (p) { return -fit(p).b; }, 0, 4, "#0F6868", 1.8));
      out.push(line("ref", g.X(v.p), 184, g.X(v.p), g.Y(m.k)), dot(g.X(v.p), g.Y(m.k), 4.5, "#0F6868"));
      return out.join("");
    },
  };
})());
