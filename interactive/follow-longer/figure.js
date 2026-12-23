/* P4, chapter 2: invented points of order two and the best curves of the orders one and two; see figure.yaml. The colours are those
   of the volume (figs/P4/_p4.py). */
chbFigure("follow-longer", (function () {

  var W = 460, H = 236, ONE = "#1D4ED8", TWO = "#0F6868";
  var P = [0.833, 0.717, 0.622, 0.547, 0.495, 0.445, 0.417, 0.398, 0.352, 0.327, 0.317, 0.298, 0.279, 0.254, 0.250, 0.245, 0.214, 0.213, 0.189, 0.187];
  function law(n, k, x) { return n === 1 ? Math.exp(-k * x) : 1 / (1 + k * x); }
  function rest(n, k, c) { var s = 0, i, d; for (i = 0; i < c; i++) { d = law(n, k, 0.2 * (i + 1)) - P[i]; s += d * d; } return Math.sqrt(s / c); }
  // the best k by cutting the range in thirds
  function best(n, c) { var a = 0.2, b = 1.4, i, p, q; for (i = 0; i < 60; i++) { p = a + (b - a) / 3; q = b - (b - a) / 3; if (rest(n, p, c) < rest(n, q, c)) { b = q; } else { a = p; } } return (a + b) / 2; }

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
      var c = Math.round(v.t / 0.2), k1 = best(1, c), k2 = best(2, c), r1 = 100 * rest(1, k1, c), r2 = 100 * rest(2, k2, c);
      return { k1: k1, k2: k2, one: r1, two: r2, part: 100 * (1 - 1 / (1 + v.t)), say: r1 < 1.3 ? "both" : r1 < 3 ? "doubt" : "clear" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, c = Math.round(v.t / 0.2), i;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 290, 194], [0, 1, 2, 3, 4], [0, 25, 50, 75, 100], vi ? "thời gian (chu kỳ bán huỷ đầu tiên)" : "time (first half-lives)", vi ? "còn lại (%)" : "left (%)", t);
      out.push(line("alt", f.X(v.t), f.Y(0), f.X(v.t), f.Y(100)));
      out.push(f.curve(function (x) { return 100 * law(1, m.k1, x); }, 0, v.t, ONE, 2));
      out.push(f.curve(function (x) { return 100 * law(2, m.k2, x); }, 0, v.t, TWO, 2));
      out.push(dot(f.X(0), f.Y(100), 2.8, "#374151"));
      for (i = 0; i < c; i++) { out.push(dot(f.X(0.2 * (i + 1)), f.Y(100 * P[i]), 2.8, "#374151")); }
      out.push(text("lab", 312, 56, vi ? "phần dư, %" : "left over, %", "start"));
      [[92, m.one, ONE, vi ? "bậc 1" : "order 1"], [140, m.two, TWO, vi ? "bậc 2" : "order 2"]].forEach(function (r) {
        out.push(text("lab", 312, r[0] - 13, r[3], "start", " " + ink("fill", r[2])));
        out.push('<rect x="312" y="' + (r[0] - 8) + '" width="' + t.f2(16 * r[1]) + '" height="15" fill-opacity="0.5" stroke-width="1" ' + ink("stroke", r[2]) + ' fill="' + r[2] + '"/>');
        out.push(text("lab", 318 + 16 * r[1], r[0] + 4, t.num(r[1], 1), "start"));
      });
      return out.join("");
    },
  };
})());
