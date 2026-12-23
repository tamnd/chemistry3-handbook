/* F5, chapter 5: the sum of the decays 1 and 2 (half each), and the best sum of two other decays that the reader chooses. The heights follow
   by least squares on 41 points. See figure.yaml. The still twin is in figs/F5/f5-05-models.py. */
chbFigure("mix-two-decays", (function () {
  var W = 460, H = 270, BLUE = "#1D4ED8", ORANGE = "#B3471B";
  function truth(t) { return 0.5 * Math.exp(-t) + 0.5 * Math.exp(-2 * t); }
  function best(a, b) {
    var pp = 0, qq = 0, pq = 0, py = 0, qy = 0, i, p, q, y, d;
    for (i = 0; i < 41; i++) { p = Math.exp(-a * i / 10); q = Math.exp(-b * i / 10); y = truth(i / 10); pp += p * p; qq += q * q; pq += p * q; py += p * y; qy += q * y; }
    d = pp * qq - pq * pq;
    return [(py * qq - qy * pq) / d, (qy * pp - py * pq) / d];
  }
  function left(h, a, b, t) { return 100 * (h[0] * Math.exp(-a * t) + h[1] * Math.exp(-b * t) - truth(t)); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick; dx and dy are the decimals of the ticks
  function plane(out, box, xs, ys, xname, yname, dx, dy, t) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, y ? dy : 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, x ? dx : 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    // a curve through points; it breaks where it leaves the plane
    function path(pts, hex, w, extra) {
      var parts = [[]];
      pts.forEach(function (p) {
        if (p[1] >= y0 && p[1] <= y1 && p[0] <= x1) parts[parts.length - 1].push(X(p[0]).toFixed(2) + "," + Y(p[1]).toFixed(2));
        else if (parts[parts.length - 1].length) parts.push([]);
      });
      return parts.map(function (q) { return q.length > 1 ? '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "") + ' points="' + q.join(" ") + '"/>' : ""; }).join("");
    }
    return { X: X, Y: Y, path: path, inside: function (y) { return y >= y0 && y <= y1; } };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = best(v.slow, v.fast), worst = 0, i;
      for (i = 0; i < 41; i++) worst = Math.max(worst, Math.abs(left(h, v.slow, v.fast, i / 10)));
      return { one: h[0], two: h[1], worst: worst, say: worst < 0.000001 ? "same" : worst < 1 ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", h = [m.one, m.two], pts = [], i, f, hex = m.say === "outside" ? ORANGE : BLUE;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [40, 26, 420, 222], [0, 1, 2, 3, 4], [-3, -2, -1, 0, 1, 2, 3], '<tspan class="it">t</tspan> (ns)', vi ? "hiệu, % của tín hiệu lúc đầu" : "difference, % of the start", 0, 0, t);
      out.push('<rect fill="currentColor" fill-opacity="0.09" x="' + f.X(0) + '" y="' + f.Y(1).toFixed(1) + '" width="' + (f.X(4) - f.X(0)) + '" height="' + (f.Y(-1) - f.Y(1)).toFixed(1) + '"/>');
      out.push(line("axis", f.X(0), f.Y(0), f.X(4), f.Y(0)));
      for (i = 0; i <= 200; i++) pts.push([i / 50, left(h, v.slow, v.fast, i / 50)]);
      out.push(f.path(pts, hex, 2.2));
      out.push(text("lab", 414, f.Y(1) - 6, vi ? "dải sai số, 1 %" : "band of the error, 1 %", "end"));
      out.push(text("lab", 414, 212, vi ? "hằng số thật: 1 và 2" : "true constants: 1 and 2", "end"));
      return out.join("");
    },
  };
})());
