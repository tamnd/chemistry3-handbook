/* F5, chapter 5: eight simulated points of a decay, and a polynomial of the degree that the reader chooses. How well does it foretell the
   reading at 2.5? See figure.yaml. The still twin is in figs/F5/f5-05-models.py. */
chbFigure("next-point", (function () {
  var W = 460, H = 280, BLUE = "#1D4ED8", ORANGE = "#B3471B", NEXT = 2.5;
  // simulated errors of five runs, in thousandths, with a spread of 20
  var RUNS = [[-13, -3, 33, 13, -33, 0, -12, 3], [3, -3, 13, 2, -11, 7, 26, 19], [4, -10, -8, -49, 36, 23, -7, 15], [21, 36, -51, -3, 20, 27, 13, 30], [-16, 5, -33, 13, 23, -9, 9, 5]];
  function points(run) { return RUNS[run - 1].map(function (e, i) { return [i / 4, Math.exp(-i / 4) + e / 1000]; }); }
  // the best polynomial, built from polynomials that stand at right angles on the eight points (three-term rule)
  function best(pts, degree) {
    var parts = [], prev = null, now = pts.map(function () { return 1; }), last = 0, k, a, b, c, s, next;
    for (k = 0; k <= degree; k++) {
      s = now.reduce(function (q, p) { return q + p * p; }, 0);
      a = now.reduce(function (q, p, i) { return q + pts[i][0] * p * p; }, 0) / s;
      c = now.reduce(function (q, p, i) { return q + p * pts[i][1]; }, 0) / s;
      b = prev ? s / last : 0;
      parts.push([a, b, c]);
      next = now.map(function (p, i) { return (pts[i][0] - a) * p - (prev ? b * prev[i] : 0); });
      prev = now; now = next; last = s;
    }
    return function (x) {
      var before = 0, here = 1, sum = 0, after;
      parts.forEach(function (p) { sum += p[2] * here; after = (x - p[0]) * here - p[1] * before; before = here; here = after; });
      return sum;
    };
  }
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
      var pts = points(v.run), f = best(pts, v.degree), mean = 0, all = 0, left = 0;
      pts.forEach(function (p) { mean += p[1] / 8; });
      pts.forEach(function (p) { all += Math.pow(p[1] - mean, 2); left += Math.pow(p[1] - f(p[0]), 2); });
      return { r2: 1 - left / all, ahead: f(NEXT), say: v.degree === 7 ? "all" : v.degree > 4 ? "wild" : v.degree > 1 ? "middle" : "stiff" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", pts = points(v.run), g = best(pts, v.degree), curve = [], i, f, x, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [44, 26, 420, 232], [0, 0.5, 1, 1.5, 2, 2.5], [-1, -0.5, 0, 0.5, 1, 1.5], '<tspan class="it">t</tspan>', vi ? "tín hiệu" : "signal", 1, 1, t);
      out.push('<rect fill="currentColor" fill-opacity="0.07" x="' + f.X(1.75).toFixed(1) + '" y="26" width="' + (f.X(2.5) - f.X(1.75)).toFixed(1) + '" height="206"/>');
      for (i = 0; i <= 500; i++) curve.push([i / 200, g(i / 200)]);
      out.push(f.path(curve, ORANGE, 2.2));
      pts.forEach(function (p) { out.push('<circle class="bg" r="4" stroke-width="1.6" stroke="currentColor" cx="' + f.X(p[0]).toFixed(1) + '" cy="' + f.Y(p[1]).toFixed(1) + '"/>'); });
      x = f.X(NEXT); y = f.Y(Math.exp(-NEXT));
      out.push(line("", x - 5, y - 5, x + 5, y + 5, ' stroke-width="2.4" ' + ink("stroke", BLUE)), line("", x - 5, y + 5, x + 5, y - 5, ' stroke-width="2.4" ' + ink("stroke", BLUE)));
      if (!f.inside(m.ahead)) out.push(text("lab", 412, m.ahead > 0 ? 42 : 222, (vi ? "ra khỏi hình: " : "out of the plot: ") + t.num(m.ahead, 1), "end", " " + ink("fill", ORANGE)));
      out.push(text("lab", 54, 204, vi ? "vòng tròn: số đo mô phỏng" : "rings: simulated readings", "start"), text("lab", 54, 220, vi ? "dấu chéo: giá trị đúng tại 2,5" : "cross: the right value at 2.5", "start"));
      return out.join("");
    },
  };
})());
