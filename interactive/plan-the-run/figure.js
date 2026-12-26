/* P4, chapter 15: two forecasts of the ratio of two waits, with their bars, for a plan that the reader chooses; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("plan-the-run", (function () {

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
  function plane(out, box, xs, ys, xname, yname, t, digits, xn, yn) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, yn ? yn(y) : t.num(y, digits || 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, xn ? xn(x) : t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, curve: function (f, a, b, hex, w) {
      var pts = [], i, x;
      for (i = 0; i <= 120; i++) { x = a + (b - a) * i / 120; pts.push(t.f2(X(x)) + "," + t.f2(Y(f(x)))); }
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
    } };
  }
  // e is the standard error of the mean logarithm of the ratios
  function err(v) { return v.s / 100 * Math.sqrt(2 / v.n); }
  function model(v) {
    var f = 100 / v.keep, g = Math.log(f) / err(v);
    return { ratio: f, half: Math.exp(2 * err(v)), g: g, say: g >= 4 ? "decides" : g >= 2 ? "perhaps" : "open" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      function lg(x) { return Math.log(x) / Math.LN10; }
      var xs = [0.5, 1, 2, 5, 10, 20].map(lg), f = plane(out, [24, 34, 424, 178], xs, [0, 3], vi ? "tỉ số hai lần chờ" : "ratio of the two waits", "", t, 0, function (x) { var r = Math.pow(10, x); return t.num(r, r < 0.9 ? 1 : 0); }, function () { return ""; });
      [[1, 2.1, "#BE123C", vi ? "peroxide không được tính" : "peroxide does not count"], [m.ratio, 0.9, "#0F6868", vi ? "peroxide được tính đủ" : "peroxide counts in full"]].forEach(function (r) {
        var a = Math.max(xs[0], lg(r[0] / m.half)), b = Math.min(xs[5], lg(r[0] * m.half)), y = f.Y(r[1]);
        out.push(line("", f.X(a), y, f.X(b), y, ' stroke-width="6" stroke-opacity="0.45" ' + ink("stroke", r[2])), line("", f.X(lg(r[0])), f.Y(0), f.X(lg(r[0])), f.Y(3), ' stroke-width="1" ' + ink("stroke", r[2])), dot(f.X(lg(r[0])), y, 4.4, r[2]));
        out.push(text("lab", f.X(b) + 8 > 300 ? f.X(a) - 8 : f.X(b) + 8, y + 4, r[3], f.X(b) + 8 > 300 ? "end" : "start", " " + ink("fill", r[2])));
      });
      return out.join("");
    },
  };
})());
