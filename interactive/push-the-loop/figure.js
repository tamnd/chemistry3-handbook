/* P4, chapter 14: one push on a loop of Lotka, at a moment and with a size that the reader chooses; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("push-the-loop", (function () {

  var W = 460, H = 226;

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


  function rate(s) { return [s[0] * (1 - s[1]), s[1] * (s[0] - 1)]; }
  function step(s, h) {
    function at(k, c) { return [s[0] + c * k[0], s[1] + c * k[1]]; }
    var a = rate(s), b = rate(at(a, h / 2)), c = rate(at(b, h / 2)), d = rate(at(c, h));
    return [s[0] + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]), s[1] + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])];
  }
  function walk(s, n) { var out = [s], i; for (i = 0; i < n; i++) { s = step(s, 0.01); out.push(s); } return out; }
  function high(s) {                                   // the highest x of the loop through s: h - ln h = V - 1
    var V = s[0] - Math.log(s[0]) + s[1] - Math.log(s[1]), a = 1, b = 20, i, c;
    for (i = 0; i < 60; i++) { c = (a + b) / 2; if (c - Math.log(c) < V - 1) a = c; else b = c; }
    return a;
  }
  function pushed(v) { var w = walk([2, 1], Math.round(v.when * 100)), s = w[w.length - 1]; return { before: w, from: s, to: [s[0] + v.push, s[1]] }; }
  function model(v) {
    var h = high(pushed(v).to), s = [h, 1], n = 0, old;
    do { old = s; s = step(s, 0.01); n += 1; } while (n < 100 || !(old[1] <= 1 && s[1] > 1));
    return { top: h, period: 0.01 * (n - 1 + (1 - old[1]) / (s[1] - old[1])), say: h > 2.05 ? "larger" : h < 1.95 ? "smaller" : "same" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var p = pushed(v), after = walk(p.to, 1600 - Math.round(v.when * 100)), f, g;
      function path(q, X, Y, hex, w) { return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + q.filter(function (r, i) { return i % 4 === 0 || i === q.length - 1; }).map(function (r) { return t.f2(X(r)) + "," + t.f2(Y(r)); }).join(" ") + '"/>'; }
      f = plane(out, [36, 26, 194, 184], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], '<tspan class="it">x</tspan>', '<tspan class="it">y</tspan>', t);
      out.push(path(walk([2, 1], 662), function (r) { return f.X(r[0]); }, function (r) { return f.Y(r[1]); }, "#6B7280", 1));
      out.push(path(after.slice(0, 1001), function (r) { return f.X(r[0]); }, function (r) { return f.Y(r[1]); }, "#86198F", 1.6));
      out.push(line("", f.X(p.from[0]), f.Y(p.from[1]), f.X(p.to[0]), f.Y(p.to[1]), ' stroke-width="2.6" ' + ink("stroke", "#BE123C")), dot(f.X(p.to[0]), f.Y(p.to[1]), 3.4, "#BE123C"));
      g = plane(out, [250, 26, 436, 184], [0, 4, 8, 12, 16], [0, 1, 2, 3, 4], '<tspan class="it">t</tspan>', '<tspan class="it">x</tspan>', t);
      function timed(q, t0) { return q.map(function (r, i) { return [t0 + 0.01 * i, r[0]]; }); }
      out.push(path(timed(p.before, 0), function (r) { return g.X(r[0]); }, function (r) { return g.Y(r[1]); }, "#6B7280", 1.6));
      out.push(path(timed(after, v.when), function (r) { return g.X(r[0]); }, function (r) { return g.Y(r[1]); }, "#86198F", 1.6));
      out.push(line("", g.X(v.when), g.Y(p.from[0]), g.X(v.when), g.Y(p.to[0]), ' stroke-width="2.6" ' + ink("stroke", "#BE123C")));
      return out.join("");
    },
  };
})());
