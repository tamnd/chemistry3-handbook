/* P4, chapter 2: the integrated law of any order from 0 to 3, with one half-life; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("order-dial", (function () {

  var W = 460, H = 236, COL = "#B45309";
  function left(n, x) { var b; if (Math.abs(n - 1) < 1e-9) { return Math.pow(0.5, x); } b = 1 + (Math.pow(2, n - 1) - 1) * x; return b > 0 ? Math.pow(b, 1 / (1 - n)) : 0; }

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
      var n = v.n, one = Math.abs(n - 1) < 1e-9;
      return { ratio: Math.pow(2, n - 1), end: n < 1 && !one ? 1 / (1 - Math.pow(2, n - 1)) : 0, two: 100 * left(n, 2), five: 100 * left(n, 5),
        say: one ? "one" : n < 1 ? "ends" : "tail" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 380, 194], [0, 1, 2, 3, 4, 5], [0, 25, 50, 75, 100], vi ? "thời gian (chu kỳ bán huỷ đầu tiên)" : "time (first half-lives)", vi ? "còn lại (%)" : "left (%)", t);
      [0, 1, 3].forEach(function (n) { out.push(f.curve(function (x) { return 100 * left(n, x); }, 0, n ? 5 : 2, "#6B7280", 0.8)); });
      out.push(text("num", f.X(1.72), f.Y(100 * left(0, 1.72)) - 6, "0", "start"), text("num", 388, f.Y(100 * left(1, 5)) + 3, "1", "start"), text("num", 388, f.Y(100 * left(3, 5)) + 3, "3", "start"));
      out.push(f.curve(function (x) { return 100 * left(v.n, x); }, 0, m.end ? Math.min(5, m.end) : 5, COL, 2.6));
      out.push(dot(f.X(1), f.Y(50), 4, COL));
      if (m.end && m.end <= 5) { out.push(dot(f.X(m.end), f.Y(0), 4, COL)); }
      out.push(text("lab", 370, 48, (vi ? "bậc " : "order ") + t.num(v.n, 1), "end", " " + ink("fill", COL)));
      return out.join("");
    },
  };
})());
