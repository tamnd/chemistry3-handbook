/* P4, chapter 14: the model of Field and Noyes with two equations, for an f that the reader chooses; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("turn-f", (function () {

  var W = 460, H = 226;
  var EPS = 0.04, SMALL = 8e-4, DT = 2.5e-4, LAST = 60;      // the two small numbers, the step and the end of the run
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


  var kept = {};
  // the run from x 0.3, z 0.1: every 40th step as [time, z]
  function run(f) {
    if (kept[f]) return kept[f];
    var x = 0.3, z = 0.1, n = Math.round(LAST / DT), out = [[0, z]], i, a, b, c, d, h = DT;
    function F(x, z) { return (x * (1 - x) - f * z * (x - SMALL) / (x + SMALL)) / EPS; }
    for (i = 1; i <= n; i++) {
      a = F(x, z); var az = x - z;
      b = F(x + h / 2 * a, z + h / 2 * az); var bz = x + h / 2 * a - z - h / 2 * az;
      c = F(x + h / 2 * b, z + h / 2 * bz); var cz = x + h / 2 * b - z - h / 2 * bz;
      d = F(x + h * c, z + h * cz); var dz = x + h * c - z - h * cz;
      x += h / 6 * (a + 2 * b + 2 * c + d); z += h / 6 * (az + 2 * bz + 2 * cz + dz);
      if (i % 40 === 0) out.push([i * h, z]);
    }
    kept[f] = out;
    return out;
  }
  function model(v) {
    var r = run(v.f), end = r.filter(function (p) { return p[0] >= LAST - 20; }).map(function (p) { return p[1]; });
    var hi = Math.max.apply(null, end), lo = Math.min.apply(null, end), mid = (hi + lo) / 2, ups = [], i;
    if (hi - lo < 0.01) return { hi: hi, lo: lo, period: 0, say: hi > 0.05 ? "little" : "much" };
    for (i = 1; i < r.length; i++) if (r[i][0] >= LAST - 20 && r[i - 1][1] < mid && r[i][1] >= mid) ups.push(r[i - 1][0] + 0.01 * (mid - r[i - 1][1]) / (r[i][1] - r[i - 1][1]));
    return { hi: hi, lo: lo, period: (ups[ups.length - 1] - ups[0]) / (ups.length - 1), say: "swing" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var f = plane(out, [46, 26, 424, 184], [0, 10, 20, 30, 40, 50, 60], [0, 0.2, 0.4, 0.6], '<tspan class="it">τ</tspan>', '<tspan class="it">z</tspan>', t, 1);
      out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", "#B45309") + ' points="' + run(v.f).filter(function (p, i) { return i % 5 === 0; }).map(function (p) { return t.f2(f.X(p[0])) + "," + t.f2(f.Y(Math.min(p[1], 0.62))); }).join(" ") + '"/>');
      return out.join("");
    },
  };
})());
