/* P4, chapter 2: four curves with one half-life under a sheet of paper; see figure.yaml. The colours are those of the volume
   (figs/P4/_p4.py). */
chbFigure("pull-the-paper", (function () {

  var W = 460, H = 236, N = [0, 0.5, 1, 2];
  function left(n, x) { var b; if (n === 1) { return Math.pow(0.5, x); } b = 1 + (Math.pow(2, n - 1) - 1) * x; return b > 0 ? Math.pow(b, 1 / (1 - n)) : 0; }

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = N.map(function (n) { return 100 * left(n, v.t / 10); });
      return { a: Math.min.apply(null, c), d: Math.max.apply(null, c), apart: Math.max.apply(null, c) - Math.min.apply(null, c), say: v.t <= 12 ? "hidden" : v.t < 20 ? "parting" : "open" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, x;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 430, 194], [0, 10, 20, 30, 40], [0, 25, 50, 75, 100], vi ? "thời gian (nhịp)" : "time (ticks)", vi ? "còn lại" : "left", t);
      N.forEach(function (n, i) {
        out.push(f.curve(function (s) { return 100 * left(n, s / 10); }, 0, n === 0 ? Math.min(20, v.t) : v.t, ["#B91C3C", "#86198F", "#1D4ED8", "#0F6868"][i], 1.8));
      });
      x = f.X(v.t) + 3;
      if (v.t < 40) { out.push('<rect class="ground" x="' + t.f2(x) + '" y="18" width="' + t.f2(438 - x) + '" height="176" fill-opacity="0.9"/>'); }
      if (v.t < 32) { out.push(text("lab", (x + 438) / 2, 112, vi ? "tờ giấy" : "the paper", "middle")); }
      N.forEach(function (n, i) { var c = 100 * left(n, v.t / 10); out.push(dot(f.X(v.t), f.Y(c), 3.4, ["#B91C3C", "#86198F", "#1D4ED8", "#0F6868"][i])); });
      return out.join("");
    },
  };
})());
