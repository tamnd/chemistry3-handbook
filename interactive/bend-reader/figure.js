/* P4, chapter 5: two constants side by side or in a row, and the line that is measured; see figure.yaml. Warm is red, cold is blue, the law is green and
   what is ready is purple, as in figs/P4/_p4_05.py. */
chbFigure("bend-reader", (function () {

  var W = 460, H = 226, R = 8.314462618, TX = 350;
  function y(e, x) { return -e * 1000 / R * (x / 1000 - 1 / TX); }                 // ln k against 1000/T, zero where both are equal
  function both(v, x) { var s = v.row ? -1 : 1; return s * Math.log(Math.exp(s * y(v.a, x)) + Math.exp(s * y(v.b, x))); }
  function slope(v, T) {
    var s = v.row ? -1 : 1, p = Math.exp(s * y(v.a, 1000 / T)), q = Math.exp(s * y(v.b, 1000 / T));
    return (v.a * p + v.b * q) / (p + q);
  }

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

  // the part of a curve that stays between y0 and y1
  function cut(p, f, a, b, y0, y1, hex, w) {
    var pts = [], i, x, y;
    for (i = 0; i <= 200; i++) { x = a + (b - a) * i / 200; y = f(x); if (y >= y0 && y <= y1) pts.push([p.X(x), p.Y(y)]); }
    return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.map(function (q) { return q[0].toFixed(1) + "," + q[1].toFixed(1); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = slope(v, 400), c = slope(v, 300);
      return { warm: w, cold: c, say: v.a === v.b ? "straight" : v.row ? "down" : "up" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [30, 26, 290, 184], [2.4, 2.6, 2.8, 3.0, 3.2, 3.4], [-8, 8], '1000/<tspan class="it">T</tspan> (K<tspan dy="-4" font-size="8">−1</tspan><tspan dy="4">)</tspan>', 'ln <tspan class="it">k</tspan>', { num: function () { return ""; }, f2: t.f2 });
      [2.4, 2.6, 2.8, 3.0, 3.2, 3.4].forEach(function (x) { out.push(text("num", f.X(x), 198, t.num(x, 1))); });
      out.push(cut(f, function (x) { return y(v.a, x); }, 2.4, 3.4, -8, 8, "#1D4ED8", 1), cut(f, function (x) { return y(v.b, x); }, 2.4, 3.4, -8, 8, "#86198F", 1));
      out.push(cut(f, function (x) { return both(v, x); }, 2.4, 3.4, -8, 8, "#0F6868", 2.8));
      out.push(text("num", 36, 178, vi ? "ấm" : "warm", "start"), text("num", 286, 40, vi ? "lạnh" : "cold", "end"));
      out.push(text("lab", 306, 48, v.row ? (vi ? "nối tiếp nhau" : "in a row") : (vi ? "song song" : "side by side"), "start"));
      [[84, vi ? "độ dốc ở 400 K" : "slope at 400 K", m.warm], [130, vi ? "độ dốc ở 300 K" : "slope at 300 K", m.cold]].forEach(function (b) {
        out.push(text("num", 306, b[0], b[1], "start"), text("lab", 306, b[0] + 17, t.num(b[2], 0) + " kJ/mol", "start"));
      });
      return out.join("");
    },
  };
})());
