/* Q1, chapter 3: a sum of the first five levels of a box, with shares that the reader sets, beside the tent and the chances of the five energies; see figure.yaml. The colours are those of the
   volume (figs/Q1/_q1.py). */
chbFigure("sum-of-ten-functions", (function () {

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
  var E1 = 0.376030;                                   // the lowest level of a box of 1 nm in eV
  function shares(v) {
    var c = [v.a, v.b, v.c, v.d, v.e], n = 0;
    c.forEach(function (x) { n += x * x; });
    return n > 0 ? c.map(function (x) { return x / Math.sqrt(n); }) : null;
  }
  function sum(c, x) { return c.reduce(function (s, a, i) { return s + a * Math.SQRT2 * Math.sin((i + 1) * Math.PI * x); }, 0); }
  function tent(x) { return Math.sqrt(3) * (x < 0.5 ? 2 * x : 2 - 2 * x); }
  function model(v) {
    var c = shares(v), e = 0, on = 0, same = 0, i;
    if (!c) return { energy: 0, first: 0, same: 0, say: "none" };
    c.forEach(function (a, i) { e += a * a * (i + 1) * (i + 1) * E1; if (Math.abs(a) > 1e-12) on += 1; });
    for (i = 1; i <= 5; i += 2) same += c[i - 1] * 4 * Math.sqrt(6) * Math.sin(i * Math.PI / 2) / (i * i * Math.PI * Math.PI);
    return { energy: e, first: 100 * c[0] * c[0], same: 100 * same * same, say: on === 1 ? "level" : 100 * same * same > 99 ? "tent" : "sum" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, g;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var c = shares(v), i;
      f = plane(out, [30, 26, 268, 178], [0, 0.5, 1], [-3, -2, -1, 0, 1, 2, 3], '<tspan class="it">x</tspan> (nm)', vi ? "tổng, đã chuẩn hoá" : "the sum, normalized", t, 0, function (x) { return t.num(x, x === 0.5 ? 1 : 0); });
      out.push(line("axis", 30, f.Y(0), 268, f.Y(0)), '<g stroke-dasharray="5 4">' + f.curve(tent, 0, 1, "#64748B", 1.3) + "</g>");
      if (c) out.push(f.curve(function (x) { return Math.max(-3, Math.min(3, sum(c, x))); }, 0, 1, "#1D4ED8", 2.3));
      g = plane(out, [318, 26, 432, 178], [0, 1], [0, 0.5, 1], vi ? "mức" : "level", vi ? "xác suất" : "chance", t, 1, function () { return ""; });
      for (i = 0; i < 5; i++) {
        var h = c ? c[i] * c[i] : 0, x = 324 + 22 * i;
        out.push('<rect fill-opacity="0.6" ' + ink("fill", "#0F6868") + ' x="' + x + '" y="' + g.Y(h).toFixed(1) + '" width="16" height="' + (g.Y(0) - g.Y(h)).toFixed(1) + '"/>', text("num", x + 8, 192, String(i + 1)));
      }
      return out.join("");
    },
  };
})());
