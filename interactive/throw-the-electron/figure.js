/* Q1, chapter 3: places of electrons drawn by lot from the square of a level of the box, sorted into 20 strips; see figure.yaml. The colours are those of the
   volume (figs/Q1/_q1.py). */
chbFigure("throw-the-electron", (function () {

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
  function square(j, x) { var s = Math.sin(j * Math.PI * x); return 2 * s * s; }
  function strip(j, i) { function G(u) { return u - Math.sin(2 * Math.PI * j * u) / (2 * Math.PI * j); } return G((i + 1) / 20) - G(i / 20); }
  // mulberry32: whole numbers of 32 bits, so that each computer draws the same places
  function lot(seed) {
    var a = seed >>> 0;
    return function () { var r; a = (a + 0x6D2B79F5) | 0; r = Math.imul(a ^ (a >>> 15), 1 | a); r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r; return ((r ^ (r >>> 14)) >>> 0) / 4294967296; };
  }
  function places(v) {
    var next = lot(1000 * v.run + v.level), out = [], x;
    while (out.length < v.n) { x = next(); if (2 * next() < square(v.level, x)) out.push(x); }
    return out;
  }
  function bars(p) { var out = [], i; for (i = 0; i < 20; i++) out.push(0); p.forEach(function (x) { out[Math.min(19, Math.floor(20 * x))] += 1; }); return out; }
  function model(v) {
    var p = places(v), b = bars(p), worst = 0, left = 0, sum = 0;
    p.forEach(function (x) { sum += x; if (x < 0.5) left += 1; });
    b.forEach(function (k, i) { worst = Math.max(worst, 100 * Math.abs(k / v.n - strip(v.level, i))); });
    return { left: 100 * left / v.n, mean: sum / v.n, worst: worst, say: v.n < 30 ? "few" : v.n < 500 ? "some" : "many" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, g;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var p = places(v), b = bars(p);
      f = plane(out, [44, 26, 424, 158], [0, 0.25, 0.5, 0.75, 1], [0, 5, 10, 15, 20], "", vi ? "phần trăm số chấm trong mỗi dải" : "percent of the dots in each strip", t, 0, function () { return ""; }, function (y) { return t.num(y, 0); });
      b.forEach(function (k, i) {
        var h = Math.min(20, 100 * k / v.n), y = f.Y(h);
        if (k) out.push('<rect fill-opacity="0.35" ' + ink("fill", "#6D28D9") + ' x="' + (f.X(i / 20) + 1).toFixed(1) + '" y="' + y.toFixed(1) + '" width="17" height="' + (f.Y(0) - y).toFixed(1) + '"/>');
      });
      out.push(f.curve(function (x) { return 5 * square(v.level, x); }, 0, 1, "#1F2328", 2));
      p.slice(0, 1000).forEach(function (x, i) { out.push(dot(f.X(x), 168 + (i * 7 % 19), v.n < 30 ? 2.6 : v.n < 300 ? 1.8 : 1.1, "#6D28D9")); });
      [0, 0.25, 0.5, 0.75, 1].forEach(function (x) { out.push(text("num", f.X(x), 204, t.num(x, x === 0.25 || x === 0.75 ? 2 : x === 0.5 ? 1 : 0))); });
      out.push(text("lab", 424, 220, '<tspan class="it">x/L</tspan>', "end"));
      if (v.n > 1000) out.push(text("lab", 44, 220, vi ? "vẽ 1000 chấm đầu tiên" : "the first 1000 dots are drawn", "start"));
      return out.join("");
    },
  };
})());
