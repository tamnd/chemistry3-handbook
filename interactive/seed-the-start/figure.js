/* P4, chapter 14: the S-curve of a step that helps itself, for a trace of the helper that the reader chooses; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("seed-the-start", (function () {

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


  // the part that has reacted, with the time in 1/(k a0)
  function done(t, b) { var e = Math.exp((1 + b) * t); return b * (e - 1) / (1 + b * e); }
  function top(b) { return Math.log(1 / b) / (1 + b); }
  function model(v) {
    var b = Math.pow(10, -v.n), s = top(b);
    return { ts: s, four: 100 * done(4, b), say: s < 4 ? "soon" : s < 9 ? "wait" : "dead" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var f = plane(out, [46, 26, 424, 184], [0, 4, 8, 12, 16], [0, 0.5, 1], '<tspan class="it">t</tspan>', t.lang === "vi" ? "phần đã phản ứng" : "part that has reacted", t, 1);
      [1, 2, 3, 4].forEach(function (n) { var b = Math.pow(10, -n); out.push(f.curve(function (x) { return done(x, b); }, 0, 16, "#6B7280", 0.8)); });
      var b = Math.pow(10, -v.n);
      out.push(f.curve(function (x) { return done(x, b); }, 0, 16, "#B45309", 2.2));
      out.push(line("ref", f.X(m.ts), f.Y(0), f.X(m.ts), f.Y(done(m.ts, b))), dot(f.X(m.ts), f.Y(done(m.ts, b)), 3.6, "#B45309"));
      return out.join("");
    },
  };
})());
